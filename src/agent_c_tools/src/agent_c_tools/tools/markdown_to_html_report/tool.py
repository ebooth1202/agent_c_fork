"""
Markdown Tools - Modern Implementation

Transforms Markdown documents into beautiful, interactive HTML reports and Word documents.
Uses registry-based architecture for cleaner, more maintainable markdown processing.
"""

import json
import logging
from pathlib import Path
from typing import TYPE_CHECKING, Optional, List

from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

# New registry-based components
from .helpers.doc_registry import DocRegistry
from .helpers.registry_builder import build_registry_and_tree, validate_registry_integrity
from .helpers.html_document_renderer import render_registry_to_html
from .services.docx_generator import DocxGenerator
from ...helpers.path_helper import (
    create_unc_path,
    ensure_file_extension,
    os_file_system_path,
    has_file_extension,
    normalize_path
)
from ...helpers.workspace_result_parser import parse_workspace_result

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from ..workspace.tool import WorkspaceTools

logger = logging.getLogger(__name__)


# Constants for magic values
class Constants:
    """Configuration constants for the markdown tools."""
    DEFAULT_TITLE = "Agent C Output Viewer"
    DEFAULT_TITLE_PLACEHOLDER = "<h3 style=\"margin:0 16px 16px 16px;\">Agent C Output Viewer</h3>"
    MARKDOWN_EXTENSIONS = ['md', 'markdown']
    DOCX_EXTENSIONS = ['.md', '.markdown']


class MarkdownToHtmlReportTools(Toolset):
    """
    Transforms your Markdown documents into beautiful, interactive HTML reports and Word documents.
    Your agent can create professional presentations, documentation, and reports that are easy to share,
    navigate, and read across different platforms and devices.
    """

    dependencies = [
        DependencySpec(package="jinja2", spec=">=3.0"),
        DependencySpec(package="markdown", spec=">=3.0"),
        DependencySpec(package="python-docx", import_name="docx", spec=">=0.8"),
        DependencySpec(package="beautifulsoup4", import_name="bs4", spec=">=4.9"),
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name="markdown_viewer", use_prefix=False)
        self.docx_converter = DocxGenerator()

    def _get_workspace_tool(self, context: 'InteractionContext') -> Optional['WorkspaceTools']:
        """Get workspace tool dependency."""
        return self.get_dependency_as("WorkspaceTools", WorkspaceTools, context)

    @agentc_tool()
    async def generate_md_viewer(
        self,
        context: 'InteractionContext',
        workspace_start: str,
        output_filename: str,
        title: str = "Agent C Output Viewer",
        files_to_ignore: Optional[List[str]] = None,
        template: str = "markdown-viewer-template.html",
        brand: str = "centric"
    ) -> str:
        """
        Generate an interactive HTML viewer for markdown files in a workspace directory.

        Args:
            workspace_start: A UNC path to either the starting folder containing the markdown files or a single markdown file
            output_filename: The name of the output HTML file to generate (can be a simple filename or full UNC path)
            title: Optional title for the HTML viewer (displayed in the sidebar)
            files_to_ignore: Optional flat list of filenames to ignore when generating the HTML viewer
            template: Optional template filename (e.g., 'markdown-viewer-template.html', 'centric-classic.html')
            brand: Optional brand configuration name (e.g., 'default', 'centric'). Controls colors, logos, and typography
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return "Error: Workspace tools not available"

        if files_to_ignore is None:
            files_to_ignore = []

        try:
            # Parse the workspace_start UNC path
            error, workspace_obj, relative_path = workspace_tool._parse_unc_path(workspace_start)

            if error:
                return f"Invalid workspace path '{workspace_start}': {error}"

            if not workspace_obj:
                return f"Workspace not found for path '{workspace_start}'"

            workspace_path = workspace_obj.name
            input_path = relative_path or ""

            # Validate and process paths
            input_path_full, output_path_full, path_error = await self._validate_and_process_paths(
                workspace_path, input_path, output_filename)
            if path_error:
                return f"Path validation error: {path_error}"

            # PIPELINE: Collect → Registry → Link Rewriting → Template

            # Step 1: Determine if input is a file or directory and collect appropriately
            if has_file_extension(input_path, Constants.MARKDOWN_EXTENSIONS):
                # Single file mode
                registry, ui_tree, warnings = await self._handle_single_file_with_registry(
                    workspace_tool, input_path_full, input_path)
            else:
                # Directory mode - use new registry builder (includes link rewriting)
                registry, ui_tree, warnings = await build_registry_and_tree(
                    workspace_tool,
                    mode='directory',
                    root_path=input_path_full,
                    files_to_ignore=files_to_ignore
                )

                # Render markdown to HTML
                logger.info("Rendering markdown to HTML...")
                registry, render_stats = render_registry_to_html(registry)
                logger.info(f"HTML rendering stats: {render_stats}")

                # Log warnings if any
                if warnings:
                    for warning in warnings:
                        logger.warning(warning)

            if not registry.by_path:
                return "No markdown files found to process"

            # Step 2: Validate registry integrity
            issues = validate_registry_integrity(registry)
            if issues:
                logger.warning(f"Registry validation issues: {issues}")

            # Step 3: Build final structure for template
            final_structure = self._build_template_structure(registry, ui_tree)

            # Step 4: Generate HTML output
            html_content, html_error = await self._generate_html_output(
                workspace_tool, final_structure, title, output_path_full, template, brand
            )
            if html_error:
                return f"HTML generation error: {html_error}"

            # Step 5: Raise media event
            await self._raise_media_event(
                context, workspace_tool, output_filename, output_path_full, len(registry.by_path)
            )

            # Return success response
            message = f"Successfully generated HTML viewer at {output_filename} with {len(registry.by_path)} files."
            if warnings:
                message += f"\n\nWarnings: {'; '.join(warnings)}"
            
            logger.debug(message)
            return message

        except Exception as e:
            logger.exception("Error generating markdown viewer")
            await context.send_tool_error(self.name, f"Error generating markdown viewer: {str(e)}")
            return f"Error generating markdown viewer: {str(e)}"

    @agentc_tool()
    async def generate_custom_md_viewer(
        self,
        context: 'InteractionContext',
        output_filename: str,
        custom_structure: str,
        workspace: Optional[str] = None,
        title: str = "Custom Markdown Viewer",
        template: str = "markdown-viewer-template.html",
        brand: str = "default"
    ) -> str:
        """
        Generate an interactive HTML viewer with custom file hierarchy structure.

        Supports three path resolution modes:
        1. Fully qualified paths: All paths start with '//' (workspace parameter not needed)
        2. Relative paths: workspace parameter provided, paths resolved against it
        3. Hybrid: Mix of fully qualified and relative paths in same structure

        Args:
            output_filename: The name of the output HTML file to generate (can be a simple filename or full UNC path)
            custom_structure: JSON string defining custom hierarchy. File paths can be fully qualified UNC paths starting with '//' or relative paths if workspace parameter provided
            workspace: Optional workspace name for resolving relative file paths. If omitted, all paths must be fully qualified UNC paths
            title: Optional title for the HTML viewer (displayed in the sidebar)
            template: Optional template filename (e.g., 'markdown-viewer-template.html', 'centric-classic.html')
            brand: Optional brand configuration name (e.g., 'default', 'centric'). Controls colors, logos, and typography
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return "Error: Workspace tools not available"

        try:
            # Parse the custom structure JSON
            try:
                custom_structure_dict = json.loads(custom_structure)
            except json.JSONDecodeError as e:
                return f"Invalid JSON in custom_structure: {str(e)}"

            # Create base path for file resolution (None if workspace not provided)
            base_path = f"//{workspace}" if workspace else None

            # NEW PIPELINE: Custom Structure → Registry → Link Rewriting → Template

            # Step 1: Build registry from custom structure (includes link rewriting)
            registry, ui_tree, warnings = await build_registry_and_tree(
                workspace_tool,
                mode='custom',
                custom_structure=custom_structure_dict,
                base_path=base_path
            )

            # Render markdown to HTML
            logger.info("Rendering markdown to HTML...")
            registry, render_stats = render_registry_to_html(registry)
            logger.info(f"HTML rendering stats: {render_stats}")

            # Log warnings if any
            if warnings:
                for warning in warnings:
                    logger.warning(warning)

            if not registry.by_path:
                return "No valid markdown files found in the custom structure"

            # Step 2: Validate registry integrity
            issues = validate_registry_integrity(registry)
            if issues:
                logger.warning(f"Registry validation issues: {issues}")

            # Step 3: Build final structure for template
            final_structure = self._build_template_structure(registry, ui_tree)

            # Step 4: Create UNC output filename and generate HTML
            output_filename = ensure_file_extension(output_filename, 'html')
            if not output_filename.startswith('//'):
                if workspace:
                    output_path_full = create_unc_path(workspace, output_filename)
                else:
                    return "When workspace is not provided, output_filename must be a fully qualified UNC path (e.g., '//workspace/path/file.html')"
            else:
                output_path_full = output_filename

            html_content, html_error = await self._generate_html_output(
                workspace_tool, final_structure, title, output_path_full, template, brand
            )
            if html_error:
                return f"HTML generation error: {html_error}"

            # Step 5: Raise media event
            await self._raise_media_event(
                context, workspace_tool, output_filename, output_path_full, len(registry.by_path)
            )

            message = f"Successfully generated custom HTML viewer at {output_filename} with {len(registry.by_path)} files."
            if warnings:
                message += f"\n\nWarnings: {'; '.join(warnings)}"
            
            logger.debug(message)
            return message

        except Exception as e:
            logger.exception("Error generating custom markdown viewer")
            await context.send_tool_error(self.name, f"Error generating custom markdown viewer: {str(e)}")
            return f"Error generating custom markdown viewer: {str(e)}"

    @agentc_tool()
    async def markdown_to_docx(
        self,
        context: 'InteractionContext',
        workspace: str,
        input_path: str,
        output_filename: Optional[str] = None,
        style: str = "default",
        include_toc: bool = True,
        page_break_level: int = 1
    ) -> str:
        """
        Convert a markdown file to Word (DOCX) format.

        Args:
            workspace: The workspace containing the markdown file
            input_path: The relative path to the markdown file to convert
            output_filename: Optional filename for the output Word document
            style: Style template to use (options: default, academic, business, minimal)
            include_toc: Whether to include a table of contents
            page_break_level: Insert page breaks before headings of this level (1-6)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return "Error: Workspace tools not available"

        if not self.docx_converter.docx_conversion_available:
            await context.send_tool_error(
                self.name,
                "Required dependencies not available. Please install python-markdown, python-docx, and beautifulsoup4."
            )
            return "Error: Required dependencies not available for DOCX conversion"

        try:
            # Process paths
            input_path_full = create_unc_path(workspace, input_path)

            if not has_file_extension(input_path_full, Constants.DOCX_EXTENSIONS):
                return f"Input file '{input_path_full}' is not a markdown file."

            input_filename = normalize_path(input_path_full).split('/')[-1]

            # Determine output path
            if not output_filename:
                # Use the same name as the input but with .docx extension
                output_filename = Path(input_filename).stem + ".docx"
                output_path_full = f"//{workspace}/{output_filename}"
            elif not output_filename.startswith('//'):
                # Ensure it has .docx extension
                output_filename = ensure_file_extension(output_filename, 'docx')
                output_path_full = f"//{workspace}/{output_filename}"
            else:
                output_path_full = output_filename

            # Read and Process the markdown file
            error, workspace_obj, relative_path = workspace_tool.validate_and_get_workspace_path(input_path_full)
            if error:
                return f"Error reading file: {error}"
            
            file_content = await workspace_obj.read_internal(relative_path)

            if file_content.startswith('{"error":'):
                return f"Error reading file: {file_content}"

            # Convert markdown to Word document
            docx_content_bytes = await self.docx_converter.convert_to_docx(
                file_content, style, include_toc, page_break_level)

            try:
                write_result = await workspace_tool.internal_write_bytes(
                    path=output_path_full,
                    data=docx_content_bytes,
                    mode="write",
                )
            except Exception as e:
                logger.error(f"Error writing docx file: {e}")
                return f"Failed to write Word document: {str(e)}"

            # Parse the write result
            success, write_data, error_msg = parse_workspace_result(write_result, "write operation")
            if not success:
                return f"Failed to write Word document: {error_msg}"

            # Get file system path
            file_system_path = os_file_system_path(workspace_tool, output_path_full)

            # Create notification for user
            markdown_content = self._build_docx_notification(
                output_filename, output_path_full, file_system_path, style
            )
            
            await context.render_media_markdown(
                markdown_content,
                sent_by_class=self.__class__.__name__,
                file_name=output_filename
            )

            return f"Successfully converted markdown to Word document at {output_path_full} (style: {style})"

        except Exception as e:
            logger.exception("Error converting markdown to Word document")
            await context.send_tool_error(self.name, f"Error converting markdown to Word document: {str(e)}")
            return f"Error converting markdown to Word document: {str(e)}"

    # Helper methods

    async def _handle_single_file_with_registry(
        self,
        workspace_tool: 'WorkspaceTools',
        input_path_full: str,
        input_path: str
    ) -> tuple[DocRegistry, list[dict], list[str]]:
        """Handle single file processing using the new registry approach."""
        try:
            error, workspace_obj, relative_path = workspace_tool.validate_and_get_workspace_path(input_path_full)
            if error:
                raise ValueError(f"Input path '{input_path}' is not accessible: {error}")

            # Read file content
            file_content = await workspace_obj.read_internal(relative_path)
            if file_content.startswith('{"error":'):
                raise ValueError(f"Error reading file at {input_path}: {file_content}")

            # Create registry with single document
            registry = DocRegistry()

            # Create DocMeta for the single file
            from .helpers.doc_registry import DocMeta

            display_name = Path(input_path).stem.replace('_', ' ').replace('-', ' ').title()

            doc = DocMeta(
                display_name=display_name,
                path=Path(input_path).name,  # Use just filename for single file
                anchors=set(),
                content=file_content
            )

            registry.add_document(doc)

            # Apply link rewriting
            from .helpers.link_rewriter import rewrite_all_documents
            registry = rewrite_all_documents(registry)

            # Render markdown to HTML
            logger.info("Rendering single file to HTML...")
            registry, render_stats = render_registry_to_html(registry)
            logger.info(f"HTML rendering stats: {render_stats}")

            # Create simple UI tree
            ui_tree = [{
                'name': display_name,
                'type': 'file',
                'path': doc.path
            }]

            logger.debug(f"Created single file registry: {input_path}")
            return registry, ui_tree, []  # No warnings for single file

        except Exception as e:
            raise ValueError(f"Error processing single file: {str(e)}")

    @staticmethod
    def _build_template_structure(registry: DocRegistry, ui_tree: list[dict]) -> list[dict]:
        """Build final structure for template injection."""
        # Get document metadata (TOC, etc.) if available
        doc_metadata = getattr(registry, '_doc_metadata', {})

        # Add content and metadata to the UI tree structure
        def add_content_to_tree(items):
            for item in items:
                if item.get('type') == 'file':
                    path = item.get('path')
                    doc = registry.by_path.get(path)
                    if doc:
                        item['content'] = doc.content  # Now HTML instead of markdown
                        # Add TOC metadata if available
                        metadata = doc_metadata.get(path, {})
                        if metadata.get('toc'):
                            item['toc'] = metadata['toc']
                elif item.get('type') == 'folder' and 'children' in item:
                    add_content_to_tree(item['children'])

        # Deep copy to avoid modifying original
        import copy
        final_structure = copy.deepcopy(ui_tree)
        add_content_to_tree(final_structure)

        return final_structure

    @staticmethod
    async def _validate_and_process_paths(workspace: str, input_path: str, output_filename: str) -> tuple:
        """Validate and process input/output paths."""
        try:
            # Normalize input path for cross-platform compatibility
            # Handle Windows root path "\\" or "\" -> convert to ""
            if input_path in ['\\', '\\\\', '/', '']:
                input_path = ""  # Root of workspace
            else:
                input_path = input_path.replace('\\', '/').strip('/')

            # Create UNC input path
            input_path_full = create_unc_path(workspace, input_path)

            # Create UNC output filename
            output_filename = ensure_file_extension(output_filename, 'html')
            if not output_filename.startswith('//'):
                output_path_full = create_unc_path(workspace, output_filename)
            else:
                output_path_full = output_filename

            return input_path_full, output_path_full, None
        except Exception as e:
            return None, None, f"Error processing paths: {str(e)}"

    async def _generate_html_output(
        self,
        workspace_tool: 'WorkspaceTools',
        final_structure: list[dict],
        title: str,
        output_path_full: str,
        template: str,
        brand: str
    ) -> tuple[Optional[str], Optional[str]]:
        """Generate HTML output from the final structure."""
        try:
            # Just-in-time import for jinja2
            try:
                from jinja2 import Environment, FileSystemLoader, select_autoescape
            except ImportError:
                return None, "jinja2 is required for HTML generation. Please install it."

            # Get template directory
            template_dir = Path(__file__).parent / 'templates'
            
            # Create Jinja environment
            env = Environment(
                loader=FileSystemLoader(str(template_dir)),
                autoescape=select_autoescape(['html', 'xml'])
            )

            # Load template
            try:
                template_obj = env.get_template(template)
            except Exception as e:
                return None, f"Failed to load template '{template}': {str(e)}"

            # Load brand configuration
            brand_config = self._load_brand_config(template_dir, brand)

            # Render template
            html_content = template_obj.render(
                title=title,
                structure=final_structure,
                brand=brand_config
            )

            # Write to workspace
            error, workspace_obj, relative_path = workspace_tool.validate_and_get_workspace_path(output_path_full)
            if error:
                return None, f"Invalid output path: {error}"

            await workspace_obj.write(relative_path, "write", html_content)

            return html_content, None

        except Exception as e:
            logger.exception("Error generating HTML output")
            return None, f"Error generating HTML output: {str(e)}"

    def _load_brand_config(self, template_dir: Path, brand: str) -> dict:
        """Load brand configuration."""
        brand_file = template_dir / 'brands' / f'{brand}.json'
        if brand_file.exists():
            try:
                with open(brand_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                logger.warning(f"Failed to load brand config '{brand}': {e}")
        
        # Return default config
        return {
            'name': brand,
            'primary_color': '#0066cc',
            'secondary_color': '#004080',
            'accent_color': '#ff6600'
        }

    async def _raise_media_event(
        self,
        context: 'InteractionContext',
        workspace_tool: 'WorkspaceTools',
        output_filename: str,
        output_path_full: str,
        file_count: int
    ):
        """Generate and raise media event for the result."""
        try:
            # Get file system path
            file_system_path = os_file_system_path(workspace_tool, output_path_full)

            # Build markdown notification
            markdown_content = f"""# 📄 HTML Viewer Generated

Successfully created interactive HTML viewer: **{output_filename}**

- **Files processed**: {file_count}
- **Output path**: `{output_path_full}`
- **File system path**: `{file_system_path}`

The HTML viewer is now available for viewing."""

            await context.render_media_markdown(
                markdown_content,
                sent_by_class=self.__class__.__name__,
                file_name=output_filename
            )
        except Exception as e:
            logger.error(f"Failed to raise media event: {str(e)}")

    def _build_docx_notification(
        self,
        output_filename: str,
        output_path: str,
        file_system_path: str,
        style: str
    ) -> str:
        """Build markdown notification for DOCX generation."""
        return f"""# 📝 Word Document Generated

Successfully created Word document: **{output_filename}**

- **Style**: {style}
- **Output path**: `{output_path}`
- **File system path**: `{file_system_path}`

The Word document is now available for download."""
