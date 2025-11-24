import re
from typing import Any, Set, TYPE_CHECKING, Tuple, Optional, MutableMapping, Union

from agent_c.interfaces import StringOrTemplate

from agent_c.prompt_rendering import template_utils, RenderStats
from agent_c.prompt_rendering.context_proxy import ContextProxy, _wrap
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.markdown_utils import as_markdown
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
                              data: MutableMapping[str, Any],
                              render_stats: Optional[RenderStats] = None,
                              replace_missing_with: Optional[str] = None) -> Tuple[str, Set[str]]:

        if isinstance(context, dict):
            eval_context = ContextProxy(context)
        else:
            eval_context = _wrap(context)

        if render_stats is None:
            render_stats = RenderStats()

        rendered_section: str = template.template
        template_vars = template.get_identifiers()

        block_vars_this_render = set()

        while len(template_vars):
            skip_blocks: set = template.skip_block_expressions
            new_skips = skip_blocks.difference(render_stats.skipped_blocks)

            if len(new_skips):
                for block in new_skips:
                    data[block] = ""
                render_stats.add_skipped_blocks(skip_blocks)
                render_stats.blocks_used.update(skip_blocks)

            new_block_vars = template.block_expressions.difference(render_stats.blocks_used)
            if len(new_block_vars):
                data.update(self.load_blocks_for_template(new_block_vars, context, data, replace_missing_with, render_stats))
                render_stats.blocks_used.update(new_block_vars)
                block_vars_this_render.update(new_block_vars)

            env = { "context": eval_context,
                    **{k: v for k, v in template_utils.__dict__.items() if not k.startswith("_")},
                    **data,
            }

            sorted_exprs, rendered_section = await template.render(env,
                                                                   as_markdown=as_markdown,
                                                                   replace_missing_with=replace_missing_with,
                                                                   render_stats=render_stats)

            render_stats.add_used_expressions([str(expr) for expr in sorted_exprs])

            template = JinjaLikeTemplate(rendered_section)
            template_vars = template.get_identifiers()

        return rendered_section, block_vars_this_render

    async def render_agent_instructions(self,
                                        context: 'InteractionContext',
                                        data: MutableMapping[str, Any],
                                        replace_missing_with: Optional[str] = None,
                                        render_stats: Optional[RenderStats] = None) -> str:
        """
        Render the agent instructions with the provided data.
        Args:
            context: 'InteractionContext': The interaction context containing data for rendering.
            data: MutableMapping[str, Any]: A dictionary containing data for rendering the template.
            replace_missing_with: Optional[str]: A string to replace missing blocks with.
            render_stats: Optional[RenderStats]: An object to collect rendering statistics.
        Returns:
            str: The rendered agent instructions as a string.
        """
        if render_stats is None:
            render_stats = RenderStats()

        data['rendered_agent_instructions'] = await self._render_template_and_clear_blocks(context.current_agent.agent_instructions,
                                                                                     context,
                                                                                     data,
                                                                                     render_stats,
                                                                                     replace_missing_with)

        agent_template = context.current_agent.template
        return await self._render_template_and_clear_blocks(agent_template,
                                                            context,
                                                            data,
                                                            render_stats,
                                                            replace_missing_with)



    async def _render_template_and_clear_blocks(self,
                                               template: StringOrTemplate,
                                               context: 'InteractionContext',
                                               data: MutableMapping[str, Any],
                                               render_stats: Optional[RenderStats] = None,
                                               replace_missing_with: Optional[str] = None) -> str:

        prompt, block_vars_this_render = await self.render_template(template,
                                                                    context,
                                                                    data,
                                                                    render_stats=render_stats,
                                                                    replace_missing_with=replace_missing_with)
        for block in block_vars_this_render:
            data[block] = ""

        return prompt

    async def render_system_prompt(self,
                                   context: 'InteractionContext',
                                   data: Optional[MutableMapping[str, Any]] = None,
                                   replace_missing_with: Optional[str] = None,
                                   render_stats: Optional[RenderStats] = None  ) -> str:
        """
        Render the prompt sections with the provided data.

        Args:
            context: 'InteractionContext': The interaction context containing data for rendering.
            data: Optional[MutableMapping[str, Any]]: A dictionary containing data for rendering the template.
            replace_missing_with: Optional[str]: A string to replace missing blocks with.
            render_stats: Optional[RenderStats]: An object to collect rendering statistics.
        Returns:
            str: The rendered prompt as a string.

        Raises:
            KeyError: If a required key is missing from the data dictionary.
            Exception: If an unexpected error occurs during rendering.
        """
        if data is None:
            data = {}
        if render_stats is None:
            render_stats = RenderStats()

        data.update({'context': context,
                     "timestamp": platform_timestamp(),
                     "escape_expr": template_utils.escape_expr,
                     "block": template_utils.block,
                     "alert": template_utils.alert,
                     "skip_block": template_utils.skip_block,
                     "template_expr": template_utils.template_expr,
                     "template_stmt": template_utils.template_stmt,
                     })

        context.populate_render_variables(context, data)
        try:
            agent_instruction_prompt = await self.render_agent_instructions(context,
                                                                            data,
                                                                            replace_missing_with,
                                                                            render_stats)
        except Exception as e:
            self.logger.exception(f"Error rendering current agent instructions: {e}", exc_info=True)
            await self.notifier.send_system_message(f"Error rendering current agent instructions: {e.__class__.__name__} {e}", "error")
            raise

        try:
            tools_template, used_blocks = context.tool_collection.create_tool_instruction_template(render_stats.blocks_used)
            rendered_tools = await self._render_template_and_clear_blocks(tools_template,
                                                                          context,
                                                                          data,
                                                                          render_stats,
                                                                          replace_missing_with)
        except Exception as e:
            self.logger.exception(f"Error rendering tool instructions: {e}", exc_info=True)
            await self.notifier.send_system_message(f"Error rendering tool instructions: {e.__class__.__name__} {e}", "error")
            raise

        full_prompt = re.sub(r'\^([{}%~#])',  # Clean up escaped special characters
                             r'\1',
                             re.sub(r'\n{4,}', # Remove excessive newlines caused by skipped blocks
                                    '\n\n\n',
                                    agent_instruction_prompt + rendered_tools))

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
                                 replace_missing_with: Optional[str] = None,
                                 render_stats: Optional[RenderStats] = None) -> MutableMapping[str, Any]:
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
                    if render_stats is not None:
                        render_stats.add_missing_blocks(var)

                    if replace_missing_with is not None:
                        data[var] = replace_missing_with
                    else:
                        data[var] = f"~@@ MISSING INSTRUCTION BLOCK `{var}` @@~"
        return data
