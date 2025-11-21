"""Office to Markdown conversion tool for Agent C."""

import logging
from typing import Optional, TYPE_CHECKING

from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c.agent_runtimes.models.interaction_context import InteractionContext
from agent_c.tools.base_workspace import WorkspacePath
from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool

if TYPE_CHECKING:
    from .business_logic.office_converter import OfficeToMarkdownConverter

from ..workspace.tool import WorkspaceTools

logger = logging.getLogger(__name__)


class OfficeToMarkdownTools(Toolset):
    """
    Enables your agent to convert office documents (Word, PowerPoint, Excel, PDF, HTML) into clean,
    readable markdown format. This makes office documents more accessible for analysis, editing,
    version control, and integration with other text-based workflows.
    """
    
    dependencies = [
        DependencySpec(package="markitdown", spec=">=0.0.1"),
    ]
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs, name="office_to_markdown")
    
    def _get_converter(self, context: InteractionContext) -> 'OfficeToMarkdownConverter':
        """Get or create converter instance (cached per user)."""
        cache = context.chat_user.tool_memcache(self.name)
        if 'converter' not in cache:
            try:
                from .business_logic.office_converter import OfficeToMarkdownConverter
                cache['converter'] = OfficeToMarkdownConverter()
            except ImportError as e:
                raise ImportError(
                    f"Failed to import OfficeToMarkdownConverter. "
                    f"The 'markitdown' package may not be installed: {e}"
                )
        return cache['converter']
    
    @agentc_tool()
    async def convert_office_to_markdown(
        self,
        context: InteractionContext,
        input_workspace: str,
        input_path: str,
        output_path: str,
        output_workspace: Optional[str] = None
    ) -> dict:
        """
        Convert an office file to markdown format.
        
        Supports Word documents (.docx, .doc), PowerPoint presentations (.pptx, .ppt),
        Excel spreadsheets (.xlsx, .xls), PDF files, and HTML files. The converted
        markdown is written to the specified output location.
        
        Args:
            input_workspace: Source workspace name containing the office file
            input_path: Source file path within workspace (e.g., 'documents/report.docx')
            output_path: Output markdown file path within workspace (e.g., 'converted/report.md')
            output_workspace: Output workspace name (defaults to input_workspace if not specified)
        """
        try:
            # Get converter instance
            try:
                converter = self._get_converter(context)
            except ImportError as e:
                await context.send_tool_error(
                    self.name,
                    f"Missing required package: {e}\n\nPlease install markitdown to use this tool."
                )
                return {
                    "success": False,
                    "error": "Missing required dependency: markitdown"
                }
            
            # Default output workspace to input workspace
            if not output_workspace:
                output_workspace = input_workspace
            
            # Get workspace tools
            workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
            if workspace_tool is None:
                await context.send_tool_error(self.name, "Workspace tools not available")
                return {"success": False, "error": "Workspace tools not available"}
            
            # Create UNC paths
            input_unc_path = f"//{input_workspace}/{input_path.lstrip('/')}"
            output_unc_path = f"//{output_workspace}/{output_path.lstrip('/')}"
            
            # Ensure output has .md extension
            if not output_unc_path.lower().endswith('.md'):
                output_unc_path += '.md'
            
            # Resolve input file path
            input_ws_path = WorkspacePath(input_unc_path, context)
            if input_ws_path.error_message:
                await context.send_tool_error(self.name, input_ws_path.error_message)
                return {"success": False, "error": input_ws_path.error_message}
            
            file_system_path = input_ws_path.os_path(mkdirs=False)
            if not file_system_path:
                error_msg = f"Could not resolve path: {input_unc_path}"
                await context.send_tool_error(self.name, error_msg)
                return {"success": False, "error": error_msg}
            
            # Check for cancellation before conversion
            if context.client_wants_cancel.is_set():
                return {"success": False, "error": "Operation cancelled by user"}
            
            # Perform conversion
            logger.info(f"Converting office file: {input_unc_path}")
            result = converter.convert_file_to_markdown(file_system_path)
            
            if not result.success:
                await context.send_tool_error(
                    self.name,
                    f"Conversion failed: {result.error_message}"
                )
                return {
                    "success": False,
                    "error": result.error_message,
                    "input_file": input_unc_path,
                    "file_type": result.file_type
                }
            
            # Check for cancellation before writing
            if context.client_wants_cancel.is_set():
                return {"success": False, "error": "Operation cancelled by user"}
            
            # Write converted markdown content
            write_result = await workspace_tool.write(
                path=output_unc_path,
                data=result.markdown_content,
                mode="write"
            )
            
            # Check if write succeeded (write returns error dict or success string)
            if isinstance(write_result, dict) and 'error' in write_result:
                await context.send_tool_error(
                    self.name,
                    f"Failed to write output file: {write_result['error']}"
                )
                return {
                    "success": False,
                    "error": f"Write failed: {write_result['error']}",
                    "input_file": input_unc_path
                }
            
            # Get OS path for output to display in UI
            output_ws_path = WorkspacePath(output_unc_path, context)
            output_file_system_path = output_ws_path.os_path(mkdirs=False) if not output_ws_path.error_message else None
            
            # Send success notification with link to file
            if output_file_system_path:
                await context.render_media_markdown(
                    f"**Office file converted to markdown**\n\n"
                    f"- Input: `{input_unc_path}`\n"
                    f"- Output: `{output_unc_path}`\n"
                    f"- File type: `{result.file_type}`\n"
                    f"- Size: {len(result.markdown_content):,} characters\n\n"
                    f"[Open converted file](file://{output_file_system_path})",
                    sent_by_class=self.__class__.__name__,
                    sent_by_function='convert_office_to_markdown'
                )
            
            logger.info(f"Successfully converted {input_unc_path} to {output_unc_path}")
            
            return {
                "success": True,
                "message": "Office file converted to markdown successfully",
                "input_file": input_unc_path,
                "output_file": output_unc_path,
                "file_type": result.file_type,
                "content_length": len(result.markdown_content),
                "metadata": result.conversion_metadata
            }
            
        except Exception as e:
            logger.exception("Error in convert_office_to_markdown")
            await context.send_tool_error(self.name, f"Unexpected error: {str(e)}")
            return {"success": False, "error": f"Unexpected error: {str(e)}"}
    
    @agentc_tool()
    async def get_conversion_info(self, context: InteractionContext) -> dict:
        """
        Get information about the office to markdown converter capabilities.
        
        Returns details about supported file types, extensions, and MIME types
        that can be converted to markdown format.
        """
        try:
            converter = self._get_converter(context)
            info = converter.get_conversion_info()
            
            return {
                "success": True,
                **info
            }
            
        except ImportError as e:
            await context.send_tool_error(
                self.name,
                f"Missing required package: {e}\n\nPlease install markitdown to use this tool."
            )
            return {
                "success": False,
                "error": "Missing required dependency: markitdown"
            }
        except Exception as e:
            logger.exception("Error in get_conversion_info")
            await context.send_tool_error(self.name, f"Error retrieving converter info: {str(e)}")
            return {"success": False, "error": f"Error retrieving converter info: {str(e)}"}
