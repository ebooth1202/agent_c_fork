import re
from typing import Dict, Any, Set, TYPE_CHECKING, Tuple, Optional

from agent_c.interfaces import StringOrTemplate
from agent_c.models.instruction_block import BaseInstructionBlock
from agent_c.prompt_rendering import template_utils
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.markdown_utils import as_markdown
from agent_c.util.string import platform_timestamp
from agent_c.prompt_rendering.jinjalike_template import JinjaLikeTemplate
from agent_c.util.registries.block import BlockRegistry
if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class PromptBuilder:

    def __init__(self, notifier,  block_loader) -> None:
        self.notifier = notifier
        self.block_loader = block_loader
        self.logger = LoggingManager(self.__class__.__name__).get_logger()


    async def render_template(self, template: JinjaLikeTemplate, context: 'InteractionContext', data: Dict[str, Any], already_used_blocks: Optional[Set[str]] = None ) -> Tuple[str, set]:
        """
        Render a single prompt section with the provided data.

        Args:
            template (JinjaLikeTemplate): The template  to render.
            data (Dict[str, Any]): A dictionary containing the data to render the section with.

        Returns:
            str: The rendered section as a string.

        Raises:
            KeyError: If a required key is missing from the data dictionary.
            Exception: If an unexpected error occurs during rendering.
        """
        try:
            if already_used_blocks is None:
                used_blocks: set = set()
            else:
                used_blocks: set = already_used_blocks.copy()


            rendered_section: str = template.template
            template_vars = template.get_identifiers()

            while len(template_vars):
                skip_blocks: set = template.skip_block_expressions
                used_blocks = used_blocks.union(skip_blocks)
                for block in skip_blocks:
                    data[block] = ""

                env = {
                    "context": context,
                    "tpl": template_utils,
                    **{k: v for k, v in template_utils.__dict__.items()
                       if not k.startswith("_")},
                    **data,
                }

                block_vars = template.block_expressions
                used_blocks = used_blocks.union(block_vars)
                if len(block_vars):
                    data.update(self.load_blocks_for_template(block_vars, context, data))

                expressions = template.get_expression_identifiers()
                for expr in expressions:
                    if expr.startswith('blocks/'):
                        continue
                    try:
                        result = eval(expr, {'__builtins__': {}}, env)
                        data[expr] = as_markdown(result)
                    except Exception as e:
                        self.logger.exception(f"Could not evaluate expression '{expr}': {e}")
                        data[expr] = f"~@@ MISSING: '{expr}' {e}  @@~"

                callables = template.get_callable_identifiers()
                for func_name in callables:
                    try:
                        func = eval(func_name, {'__builtins__': {}}, env)
                        if callable(func):
                            data[func_name] = as_markdown(func())
                        else:
                            data[func_name] = as_markdown(func)
                    except Exception as e:
                        self.logger.exception(f"Could not call function '{func_name}': {e}")
                        data[func_name] = '~@@ MISSING: var @@~'

                async_callables = template.get_async_callable_identifiers()
                for func_name in async_callables:
                    try:
                        func = eval(func_name, {'__builtins__': {}}, env)
                        if callable(func):
                            data[func_name] = as_markdown(await func())
                        else:
                            data[func_name] = as_markdown(func)
                    except Exception as e:
                        self.logger.exception(f"Could not call async function '{func_name}': {e}")
                        data[func_name] = '~@@ MISSING: var @@~'

                rendered_section = template.substitute(data)

                template = JinjaLikeTemplate(rendered_section)
                template_vars = template.get_identifiers()
                for used_block in used_blocks:
                    data[used_block] = ""

            return rendered_section.replace("\\{", "{").replace("\\}", "}"), used_blocks
        except KeyError as e:
            missing_key = str(e).strip("'")
            data[missing_key] = missing_key
            return await self.render_template(template, context, data)

    async def render_system_prompt(self, starting_template: StringOrTemplate,  context: 'InteractionContext', data: Optional[Dict[str, Any]] = None) -> str:
        """
        Render the prompt sections with the provided data.

        Args:
            context: 'InteractionContext': The interaction context containing data for rendering.
        Returns:
            str: The rendered prompt as a string.

        Raises:
            KeyError: If a required key is missing from the data dictionary.
            Exception: If an unexpected error occurs during rendering.
        """
        if data is None:
            data = {}

        data.update({'context': context, "timestamp": platform_timestamp()})
        context.populate_render_variables(context, data)
        used_blocks: set = set()

        try:
            if hasattr(context, 'current_agent') and context.current_agent is not None:
                agent_instruction_prompt, new_used_blocks = await self.render_template(starting_template, context, data)
                used_blocks = used_blocks.union(new_used_blocks)
                data['rendered_agent_instructions'] = agent_instruction_prompt
        except Exception as e:
            self.logger.exception(f"Error rendering current agent instructions: {e}")
            await self.notifier.send_system_message(f"Error rendering current agent instructions: {e}", "warning")
            raise

        try:
            agent_instruction_prompt, new_used_blocks = await self.render_template(starting_template, context, data, used_blocks)
            used_blocks = used_blocks.union(new_used_blocks)
        except Exception as e:
            self.logger.exception(f"Error rendering agent instructions: {e}")
            await self.notifier.send_system_message(f"Error rendering agent instructions: {e}", "warning")
            raise

        agent_instruction_blocks =[]
        agent_instructions = []
        for source in context.tool_collection.tool_source_instance_list:
            if source.agent_instructions is not None:
                if str(source.agent_instructions).startswith("blocks/"):
                    agent_instruction_blocks.append(str(source.agent_instructions))
                elif len(str(source.agent_instructions).strip()) > 0:
                    agent_instructions.append(source.agent_instructions)

        tool_block_expressions = ["{{ " + block + " }}" for block in agent_instruction_blocks if block not in used_blocks]


        try:
            tool_template = JinjaLikeTemplate("\n\n".join(tool_block_expressions + agent_instructions))
            rendered_tools, _ = await self.render_template(tool_template, context, data, used_blocks)
        except Exception as e:
            self.logger.exception(f"Error rendering tool instructions: {e}")
            await self.notifier.send_system_message(f"Error rendering tool instructions: {e}", "warning")
            raise

        full_prompt = agent_instruction_prompt + rendered_tools
        re.sub(r'\n{4,}', '\n\n\n', full_prompt)
        return full_prompt

    @staticmethod
    def _try_get_block(key: str) -> Optional[BaseInstructionBlock]:
        try:
            block = BlockRegistry.create(key=key)
            return block
        except Exception:
            return None

    def load_blocks_for_template(self, block_vars: Set[str], context: 'InteractionContext',   data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Load blocks for the given template using the block loader.

        Args:
            block_vars (Set[str]): A set of block variable names to load.
            data (Dict[str, Any]): A dictionary containing the data to use for loading blocks.
        Returns:
            Dict[str, Any]: The updated data dictionary with loaded blocks.
        """
        for var in block_vars:
            if var.startswith("block/") or var.startswith("blocks/") and var not in data:
                key = var.replace("block/", "blocks/")
                block = self._try_get_block(context.chat_session.active_workspace.name + "/" + key)
                if block is None:
                    block = self._try_get_block(key)
                if block is not None:
                    data[var] = block.template.template
                else:
                    data[var] = f"MISSING INSTRUCTION BLOCK `{var}`"
                    self.logger.warning(f"Warning! The block '{var}' could not be found.")
                    # await self.notifier.send_system_message(f"Warning! The block '{var}' could not be found.", "warning")

        return data
