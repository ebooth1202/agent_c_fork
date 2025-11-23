import re
from typing import Dict, Any, Set, TYPE_CHECKING, Tuple, Optional, MutableMapping

from agent_c.interfaces import StringOrTemplate

from agent_c.prompt_rendering import template_utils
from agent_c.prompt_rendering.context_proxy import ContextProxy, _wrap
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.string import platform_timestamp
from agent_c.prompt_rendering.jinjalike_template import JinjaLikeTemplate
from agent_c.util.registries.block import BlockRegistry
if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c.models.instruction_block import BaseInstructionBlock


class PromptBuilder:

    def __init__(self, notifier,  block_loader) -> None:
        self.notifier = notifier
        self.block_loader = block_loader
        self.logger = LoggingManager(self.__class__.__name__).get_logger()

    async def render_template(self,
                              template: JinjaLikeTemplate,
                              context: 'InteractionContext',
                              data: Dict[str, Any],
                              already_used_blocks: Optional[Set[str]] = None,
                              replace_missing_with: Optional[str] = None) -> Tuple[str, set]:

        if isinstance(context, dict):
            eval_context = ContextProxy(context)
        else:
            eval_context = _wrap(context)

        if already_used_blocks is None:
            used_blocks: set = set()
        else:
            used_blocks: set = already_used_blocks.copy()

        rendered_section: str = template.template
        template_vars = template.get_identifiers()
        expressions_used: set = set()

        while len(template_vars):
            skip_blocks: set = template.skip_block_expressions
            used_blocks = used_blocks.union(skip_blocks)
            for block in skip_blocks:
                data[block] = ""

            block_vars = template.block_expressions
            used_blocks = used_blocks.union(block_vars)
            if len(block_vars):
                data.update(self.load_blocks_for_template(block_vars, context, data, replace_missing_with))

            env = {
                "context": eval_context,
                "logic": template_utils,
                **{k: v for k, v in template_utils.__dict__.items()
                   if not k.startswith("_")},
                **data,
            }

            sorted_exprs, rendered_section = await template.render(env, replace_missing_with=replace_missing_with)
            expressions_used = expressions_used.union(set([str(expr) for expr in sorted_exprs]))
            template = JinjaLikeTemplate(rendered_section)
            template_vars = template.get_identifiers()

        render_expressions_used: set = set(context.chat_session.metadata.get('render_expressions_used'))
        if render_expressions_used is not None:
            render_expressions_used = render_expressions_used.union(expressions_used)
        else:
            render_expressions_used = expressions_used

        context.chat_session.metadata['render_expressions_used'] = render_expressions_used
        return rendered_section, used_blocks


    async def render_system_prompt(self,
                                   starting_template: StringOrTemplate,
                                   context: 'InteractionContext',
                                   data: Optional[MutableMapping[str, Any]] = None,
                                   replace_missing_with: Optional[str] = None) -> str:
        """
        Render the prompt sections with the provided data.

        Args:
            starting_template: The starting template to render.
            context: 'InteractionContext': The interaction context containing data for rendering.
            data: Optional[MutableMapping[str, Any]]: A dictionary containing data for rendering the template.
        Returns:
            str: The rendered prompt as a string.

        Raises:
            KeyError: If a required key is missing from the data dictionary.
            Exception: If an unexpected error occurs during rendering.
        """
        if data is None:
            data = {}

        data['missing_blocks'] = set()
        data['render_expressions_used'] = set()
        data['blocks_used_in_last_render'] = set()
        context.chat_session.metadata['render_expressions_used'] = set()
        context.chat_session.metadata['blocks_used_in_last_render'] = set()
        context.chat_session.metadata['missing_blocks']  = set()


        data.update({'context': context, "timestamp": platform_timestamp()})
        context.populate_render_variables(context, data)
        used_blocks: set = set()

        try:
            if hasattr(context, 'current_agent') and context.current_agent is not None:
                agent_instruction_prompt, new_used_blocks = await self.render_template(context.current_agent.agent_instructions, context, data, used_blocks, replace_missing_with)
                used_blocks = used_blocks.union(new_used_blocks)
                for block in new_used_blocks:
                    data[block] = ""
                data['rendered_agent_instructions'] = agent_instruction_prompt
        except Exception as e:
            self.logger.exception(f"Error rendering current agent instructions: {e}", exc_info=True)
            await self.notifier.send_system_message(f"Error rendering current agent instructions: {e.__class__.__name__} {e}", "error")
            raise

        try:
            agent_instruction_prompt, new_used_blocks = await self.render_template(starting_template, context, data, used_blocks, replace_missing_with)
            used_blocks = used_blocks.union(new_used_blocks)
            for block in new_used_blocks:
                data[block] = ""
        except Exception as e:
            self.logger.exception(f"Error rendering starting template: {e}", exc_info=True)
            await self.notifier.send_system_message(f"Error rendering starting template: {e.__class__.__name__} {e}", "error")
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
            rendered_tools, _ = await self.render_template(tool_template, context, data, used_blocks, replace_missing_with)
        except Exception as e:
            self.logger.exception(f"Error rendering tool instructions: {e}", exc_info=True)
            await self.notifier.send_system_message(f"Error rendering tool instructions: {e.__class__.__name__} {e}", "error")
            raise

        full_prompt = re.sub(r'\^([{}%~#])',  # Clean up escaped special characters
                             r'\1',
                             re.sub(r'\n{4,}', # Remove excessive newlines caused by skipped blocks
                                    '\n\n\n',
                                    agent_instruction_prompt + rendered_tools))
        render_expressions_used = list(context.chat_session.metadata['render_expressions_used'])
        context.chat_session.metadata['render_expressions_used'] = [expr for expr in render_expressions_used if not expr.startswith("block/") and not expr.startswith("blocks/")]
        context.chat_session.metadata['blocks_used_in_last_render'] = list(used_blocks)
        context.chat_session.metadata['missing_blocks'] = list(context.chat_session.metadata.get('missing_blocks', []))
        return full_prompt

    @staticmethod
    def _try_get_block(key: str) -> Optional['BaseInstructionBlock']:
        try:
            block = BlockRegistry.create(key=key)
            return block
        except Exception:
            return None

    def load_blocks_for_template(self,
                                 block_vars: Set[str],
                                 context: 'InteractionContext',
                                 data: MutableMapping[str, Any],
                                 replace_missing_with: Optional[str] = None) -> MutableMapping[str, Any]:
        """
        Load blocks for the given template using the block loader.

        Args:
            block_vars (Set[str]): A set of block variable names to load.
            context (InteractionContext): The interaction context.
            data (MutableMapping[str, Any]): A dictionary containing the data to use for loading blocks.
            replace_missing_with (Optional[str]): A string to replace missing blocks with.
        Returns:
            MutableMapping[str, Any]: The updated data dictionary with loaded blocks.
        """
        for var in block_vars:
            if var.startswith("block/") or var.startswith("blocks/") and var not in data:
                key = var.replace("block/", "blocks/").removesuffix('.yaml').removesuffix(".md")
                if hasattr(context, 'chat_session'):
                    block = self._try_get_block(context.chat_session.active_workspace.name + "/" + key)
                else:
                    block = None

                if block is None:
                    block = self._try_get_block(key)

                if block is not None:
                    data[var] = block.template.template
                else:
                    self.logger.warning(f"Warning! The block '{var}' could not be found.")
                    missing_blocks_list: set= data.get('missing_blocks', set())
                    missing_blocks_list.add(var)
                    data['missing_blocks'] = missing_blocks_list

                    if replace_missing_with is not None:
                        data[var] = replace_missing_with
                    else:
                        data[var] = f"~@@ MISSING INSTRUCTION BLOCK `{var}` @@~"
        return data
