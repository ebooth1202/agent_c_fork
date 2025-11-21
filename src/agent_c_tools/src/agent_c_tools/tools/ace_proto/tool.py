"""ACE Proto Code Analysis Toolset

Provides AI agents with comprehensive source code analysis capabilities across
multiple programming languages using the ACE Proto (ts_tool) library.
"""

import re
from typing import Optional, Tuple, TYPE_CHECKING
from datetime import datetime

from agent_c.tools import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c.util.uncish_path import UNCishPath
from agent_c_tools.helpers.token_helper import is_content_too_large

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c_tools.tools.workspace.tool import WorkspaceTools

# Import ACE Proto API with just-in-time import pattern
try:
    from ts_tool import api as ace_proto
except ImportError:
    ace_proto = None


class AceProtoTools(Toolset):
    """
    Provides your agent with advanced source code analysis capabilities. Your agent can analyze code
    structure, extract entities, get summaries, and understand code across multiple programming languages
    including Python, JavaScript, TypeScript, Java, C#, Go, Rust, and more.
    
    All analysis results are automatically saved to the code_explorer folder for future reference.
    """
    name: str = "agent_code_explorer"
    prefix_tool_names: bool = False
    
    dependencies = [
        DependencySpec(package="ts-tool", import_name="ts_tool", spec=">=0.1.0")
    ]

    def __init__(self, **kwargs):
        """Initialize the ACE Proto toolset.
        
        Args:
            **kwargs: Keyword arguments passed to parent Toolset class.
        """
        super().__init__(**kwargs)
        
        # Get workspace tools dependency
        self.workspace_tools: Optional['WorkspaceTools'] = None

        # Verify ACE Proto is available
        if ace_proto is None:
            self.valid = False
            self.logger.error("ACE Proto (ts_tool) is not installed. This toolset will not function.")

    # ===== Helper Methods =====

    def _get_workspace_tools(self, context: 'InteractionContext') -> Optional['WorkspaceTools']:
        """Get workspace tools instance lazily.
        
        Args:
            context: Tool context for the operation
            
        Returns:
            WorkspaceTools instance or None if not available
        """
        if self.workspace_tools is None:
            self.workspace_tools = self.get_dependency_as("WorkspaceTools", WorkspaceTools, context)
        return self.workspace_tools

    def _validate_and_parse_path(
        self, 
        path: str, 
        context: 'InteractionContext'
    ) -> Tuple[Optional[str], Optional[str], Optional[str]]:
        """Validate UNC path and extract workspace name and relative path.
        
        Args:
            path: UNC-style path like //workspace/src/file.py
            context: Tool context for the operation
            
        Returns:
            Tuple of (error_message, workspace_name, relative_path).
            If error_message is not None, other values should be ignored.
        """
        unc_path = UNCishPath(path)
        if unc_path.source not in context.chat_user.workspaces:
            return f"Workspace '{unc_path.source}' is not accessible.", None, None

        return None, unc_path.source, unc_path.path

    @staticmethod
    def _sanitize_filename(path: str) -> str:
        """Convert UNC path to safe filename component.
        
        Args:
            path: UNC-style path like //workspace/src/database/manager.py
            
        Returns:
            Sanitized filename like src_database_manager_py
        """
        # Remove leading //workspace_name/
        cleaned = re.sub(r'^//[^/]+/', '', path)
        
        # Replace path separators with underscores
        cleaned = cleaned.replace('/', '_').replace('\\', '_')
        
        # Replace dots with underscores (except we keep extension-like patterns)
        cleaned = cleaned.replace('.', '_')
        
        return cleaned

    def _generate_filename(
        self,
        source_path: Optional[str],
        operation: str,
        start_line: Optional[int] = None,
        end_line: Optional[int] = None,
        entity_name: Optional[str] = None
    ) -> str:
        """Generate filename for analysis results.
        
        Args:
            source_path: Source file UNC path (None for snippets)
            operation: Operation type (analyze, summary, entity, etc.)
            start_line: Optional start line for range analysis
            end_line: Optional end line for range analysis
            entity_name: Optional entity name for entity extraction
            
        Returns:
            Generated filename with .md extension
        """
        if source_path is None:
            # Snippet analysis - use timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            return f"snippet_{timestamp}.md"
        
        # Sanitize the source path
        base = self._sanitize_filename(source_path)
        
        # Build filename based on operation type
        if start_line is not None and end_line is not None:
            # Range analysis
            return f"{base}_lines_{start_line}_{end_line}_{operation}.md"
        elif entity_name:
            # Entity extraction
            safe_entity = entity_name.replace('.', '_').replace('/', '_')
            return f"{base}_entity_{safe_entity}.md"
        else:
            # Standard analysis
            return f"{base}_{operation}.md"

    async def _read_file(self, file_path: str, context: 'InteractionContext') -> str:
        """Read file content via workspace tools.
        
        Args:
            file_path: UNC path to file
            context: Tool context for the operation
            
        Returns:
            File content as string
            
        Raises:
            Exception: If file cannot be read
        """
        ws_tools = self._get_workspace_tools(context)
        if ws_tools is None:
            raise Exception("Workspace tools not available")
            
        result = await ws_tools.read(
            path=file_path,
            context=context,
            encoding='utf-8',
            max_tokens=25000000  # Internal reads
        )
        
        # Check if result is an error
        if result.startswith('Error:') or result.startswith('ERROR:'):
            raise Exception(result)
        
        return result

    async def _save_analysis(
        self,
        content: str,
        location: str,
        context: 'InteractionContext'
    ) -> str:
        """Save analysis to file, creating directories as needed.
        
        Args:
            content: Markdown content to save
            location: UNC path where to save
            context: Tool context for the operation
            
        Returns:
            The path where file was saved
            
        Raises:
            Exception: If file cannot be written
        """
        ws_tools = self._get_workspace_tools(context)
        if ws_tools is None:
            raise Exception("Workspace tools not available")
            
        result = await ws_tools.write(
            context=context,
            path=location,
            data=content,
            mode='write'
        )

        # Check if result indicates an error
        if 'error' in result.lower():
            raise Exception(f"Failed to save analysis: {result}")
        
        return location

    @staticmethod
    def _format_result(markdown: str, save_path: str, return_analysis: bool) -> str:
        """Format the return string consistently.
        
        Args:
            markdown: The analysis markdown content
            save_path: Path where file was saved
            return_analysis: Whether to include full markdown
            
        Returns:
            Formatted result string
        """
        if return_analysis:
            return f"Analysis saved to {save_path}\n\n{markdown}"
        else:
            return f"Analysis saved to {save_path}"

    # ===== Tool Methods =====
    @agentc_tool()
    async def explore_code_file(
        self,
        context: 'InteractionContext',
        file_path: str,
        compact: bool = False,
        language: Optional[str] = None,
        save_location: Optional[str] = None,
        return_analysis: bool = True
    ) -> str:
        """
        Analyze a source code file and extract complete structure including all classes, 
        functions, methods, and variables with full details. Results are saved for future reference.
        
        Performs comprehensive analysis of a source code file, extracting all classes,
        functions, methods, and variables. Results include signatures, documentation, and line numbers.
        
        Args:
            file_path: UNC path to the source file to analyze (e.g., //workspace/src/mycode.py)
            compact: If True, generates a more compact analysis. Defaults to False for full detail.
            language: Optional programming language override. If not provided, language will be auto-detected.
            save_location: Optional UNC path where analysis should be saved. If not provided, 
                saves to //workspace/code_explorer/{filename}_explore.md
            return_analysis: If True (default), returns full analysis markdown. 
                If False, only returns the save location path.
                
        Returns:
            Markdown analysis or save path, depending on return_analysis parameter
        """
        try:
            if ace_proto is None:
                await context.send_tool_error(
                    self.name,
                    ":::warning\nIn order to use the code exploration tools, ts-tool must be installed on the system"
                )
                return "ERROR: ACE Proto (ts_tool) is not installed"

            # Read file content
            self.logger.info(f"Reading file: {file_path}")
            code = await self._read_file(file_path, context)

            params = {
                "code": code,
                "format": 'markdown',
                "style": "compact" if compact else "standard",
            }
            if language:
                params["language"] = language

            # Call ACE Proto API for comprehensive code exploration
            self.logger.info(f"Analyzing code structure for: {file_path}")
            result = ace_proto.explore_code(**params)

            if not result:
                return f"ERROR: Analysis returned no results for {file_path}"

            should_save = save_location or is_content_too_large(result, context)

            if should_save:
                # Generate save location if not provided
                if not save_location:
                    error, workspace_name, _ = self._validate_and_parse_path(file_path, context)
                    if error:
                        return f"ERROR: Invalid file path: {error}"
                    filename_base = self._generate_filename(
                        file_path, 
                        f"explore_{'compact' if compact else 'standard'}"
                    )
                    save_location = f"//{workspace_name}/code_explorer/{filename_base}"

                # Save results
                self.logger.info(f"Saving analysis to: {save_location}")
                await self._save_analysis(result, save_location, context)

                # Format and return
                return self._format_result(result, save_location, return_analysis)
            else:
                # Content is small enough and save not requested, just return it directly
                return result

        except Exception as e:
            self.logger.error(f"Error in explore_code_file: {str(e)}")
            return f"ERROR: {str(e)}"

    @agentc_tool()
    async def get_public_interface(
        self,
        context: 'InteractionContext',
        file_path: str,
        language: Optional[str] = None,
        save_location: Optional[str] = None,
        return_analysis: bool = True
    ) -> str:
        """
        Extract only the public interface from code (public classes, functions, methods). 
        Filters out private/internal implementation details.
        
        Extracts only the public elements of the code, such as public classes,
        functions, and constants, filtering out private implementation details.
        
        Args:
            file_path: UNC path to the source file to analyze
            language: Optional programming language override. Auto-detected if not provided.
            save_location: Optional UNC path where results should be saved. 
                Defaults to //workspace/code_explorer/{filename}_public_interface.md
            return_analysis: If True (default), returns full interface markdown. 
                If False, only returns save location.
                
        Returns:
            Markdown interface description or save path
        """
        try:
            if ace_proto is None:
                await context.send_tool_error(
                    self.name,
                    ":::warning\nIn order to use the code exploration tools, ts-tool must be installed on the system"
                )
                return "ERROR: ACE Proto (ts_tool) is not installed"

            code = await self._read_file(file_path, context)

            params = {
                "code": code,
                "format": 'markdown'
            }
            if language:
                params["language"] = language

            result = ace_proto.get_public_interface(**params)

            should_save = save_location or is_content_too_large(result, context)
            if should_save:
                if not save_location:
                    error, workspace_name, _ = self._validate_and_parse_path(file_path, context)
                    if error:
                        return f"ERROR: Invalid file path: {error}"
                    filename_base = self._generate_filename(file_path, "public_interface")
                    save_location = f"//{workspace_name}/code_explorer/{filename_base}"

                await self._save_analysis(result, save_location, context)
                return self._format_result(result, save_location, return_analysis)
            else:
                return result

        except Exception as e:
            self.logger.error(f"Error in get_public_interface: {str(e)}")
            return f"ERROR: {str(e)}"

    @agentc_tool()
    async def get_entity_from_file(
        self,
        context: 'InteractionContext',
        file_path: str,
        entity_type: str,
        entity_name: str,
        detail_level: str = "full",
        language: Optional[str] = None,
        save_location: Optional[str] = None,
        return_analysis: bool = True
    ) -> str:
        """
        Extract a specific entity (class, function, method, or variable) from code by name 
        with configurable detail level.
        
        Extracts a specific named entity (class, function, method, or variable) from
        the code with the specified level of detail.
        
        Args:
            file_path: UNC path to the source file
            entity_type: Type of entity to extract: 'class', 'function', 'method', or 'variable'
            entity_name: Name of the entity to extract
            detail_level: Level of detail: 'summary' (basic info), 'signature' (signature only), 
                or 'full' (complete with source code). Default is 'full'.
            language: Optional programming language override. Auto-detected if not provided.
            save_location: Optional UNC path where results should be saved. 
                Defaults to //workspace/code_explorer/{filename}_entity_{entityname}.md
            return_analysis: If True (default), returns full entity markdown. 
                If False, only returns save location.
                
        Returns:
            Markdown entity description or save path
        """
        try:
            if ace_proto is None:
                await context.send_tool_error(
                    self.name,
                    ":::warning\nIn order to use the code exploration tools, ts-tool must be installed on the system"
                )
                return "ERROR: ACE Proto (ts_tool) is not installed"

            # Validate detail_level
            if detail_level not in ["summary", "signature", "full"]:
                return f"ERROR: Invalid detail_level '{detail_level}'. Must be 'summary', 'signature', or 'full'."

            code = await self._read_file(file_path, context)

            params = {
                "code": code,
                "entity_type": entity_type,
                "entity_name": entity_name,
                "detail_level": detail_level,
                "format": 'markdown'
            }
            if language:
                params["language"] = language

            result = ace_proto.get_entity(**params)

            should_save = save_location or is_content_too_large(result, context, max_tokens=15000)

            if should_save:
                # Generate save location if not provided
                if not save_location:
                    error, workspace_name, _ = self._validate_and_parse_path(file_path, context)
                    if error:
                        return f"ERROR: Invalid file path: {error}"
                    filename_base = self._generate_filename(file_path, "entity", entity_name=entity_name)
                    save_location = f"//{workspace_name}/code_explorer/{filename_base}"

                await self._save_analysis(result, save_location, context)
                return self._format_result(result, save_location, return_analysis)
            else:
                return result

        except Exception as e:
            self.logger.error(f"Error in get_entity_from_file: {str(e)}")
            return f"ERROR: {str(e)}"

    @agentc_tool()
    async def get_entity_documentation(
        self,
        context: 'InteractionContext',
        file_path: str,
        entity_type: str,
        entity_name: str = "",
        language: Optional[str] = None
    ) -> str:
        """
        Get just the documentation/docstring for a specific entity or module without source code.
        
        Extracts just the documentation/docstring of a specific entity or the module
        itself, without source code or other details.
        
        Args:
            file_path: UNC path to the source file
            entity_type: Type of entity: 'class', 'function', 'method', or 'module' (for module-level docs)
            entity_name: Name of the entity (leave empty string for module-level documentation)
            language: Optional programming language override. Auto-detected if not provided.
            
        Returns:
            Documentation string
        """
        try:
            if ace_proto is None:
                await context.send_tool_error(
                    self.name,
                    ":::warning\nIn order to use the code exploration tools, ts-tool must be installed on the system"
                )
                return "ERROR: ACE Proto (ts_tool) is not installed"

            code = await self._read_file(file_path, context)

            params = {
                "code": code,
                "entity_type": entity_type,
                "entity_name": entity_name,
            }
            if language:
                params["language"] = language

            docs = ace_proto.get_documentation(**params)

            if docs is None:
                target = "module" if entity_type == "module" else f"{entity_type} '{entity_name}'"
                return f"INFORMATION: No documentation found for {target} in {file_path}"

            result = f"{entity_name or 'Module'}\n\n{docs}"

            return result

        except Exception as e:
            self.logger.error(f"Error in get_entity_documentation: {str(e)}")
            return f"ERROR: {str(e)}"

    @agentc_tool()
    async def get_entity_source(
        self,
        context: 'InteractionContext',
        file_path: str,
        entity_type: str,
        entity_name: str,
        language: Optional[str] = None,
        save_location: Optional[str] = None,
        return_analysis: bool = True
    ) -> str:
        """
        Get the source code for a specific entity (class, function, method, or variable) 
        without additional metadata.
        
        Extracts just the source code of a specific entity without additional metadata.
        
        Args:
            file_path: UNC path to the source file
            entity_type: Type of entity: 'class', 'function', 'method', or 'variable'
            entity_name: Name of the entity
            language: Optional programming language override. Auto-detected if not provided.
            save_location: Optional UNC path where source should be saved. 
                Defaults to //workspace/code_explorer/{filename}_entity_{entityname}_source.md
            return_analysis: If True (default), returns the source code to the agent. 
                If False, only returns save location.
                
        Returns:
            Source code or save path
        """
        try:
            if ace_proto is None:
                await context.send_tool_error(
                    self.name,
                    ":::warning\nIn order to use the code exploration tools, ts-tool must be installed on the system"
                )
                return "ERROR: ACE Proto (ts_tool) is not installed"

            code = await self._read_file(file_path, context)

            params = {
                "code": code,
                "entity_type": entity_type,
                "entity_name": entity_name,
            }
            if language:
                params["language"] = language

            source = ace_proto.get_source_code(**params)

            if source is None:
                return f"ERROR: Entity '{entity_name}' of type '{entity_type}' not found in {file_path}"

            # Determine if we should save
            should_save = save_location or is_content_too_large(source, context)

            if should_save:
                # Generate save location if not provided
                if not save_location:
                    error, workspace_name, _ = self._validate_and_parse_path(file_path, context)
                    if error:
                        return f"ERROR: Invalid file path: {error}"
                    filename_base = self._generate_filename(
                        file_path, "source", entity_name=entity_name
                    )
                    save_location = f"//{workspace_name}/code_explorer/{filename_base}"

                # tiny markdown formatting
                result = f"# Source: {entity_name} ({entity_type})\n\n```\n{source}\n```"
                await self._save_analysis(result, save_location, context)
                return self._format_result(result, save_location, return_analysis)
            else:
                # Content is small enough, just return it directly
                return source

        except Exception as e:
            self.logger.error(f"Error in get_entity_source: {str(e)}")
            return f"ERROR: {str(e)}"

    @agentc_tool()
    async def get_entity_signature(
        self,
        context: 'InteractionContext',
        file_path: str,
        entity_type: str,
        entity_name: str,
        language: Optional[str] = None
    ) -> str:
        """
        Get just the signature of a specific entity (class, function, or method) 
        without implementation details.
        
        Extracts just the signature (declaration) of a specific entity without
        implementation details or documentation.
        
        Args:
            file_path: UNC path to the source file
            entity_type: Type of entity: 'class', 'function', or 'method'
            entity_name: Name of the entity
            language: Optional programming language override. Auto-detected if not provided.
            
        Returns:
            Signature string
        """
        try:
            if ace_proto is None:
                await context.send_tool_error(
                    self.name,
                    ":::warning\nIn order to use the code exploration tools, ts-tool must be installed on the system"
                )
                return "ERROR: ACE Proto (ts_tool) is not installed"

            code = await self._read_file(file_path, context)

            params = {
                "code": code,
                "entity_type": entity_type,
                "entity_name": entity_name,
            }
            if language:
                params["language"] = language

            signature = ace_proto.get_signature(**params)

            if signature is None:
                return f"ERROR: Entity '{entity_name}' of type '{entity_type}' not found in {file_path}"

            result = f"# Signature: {entity_name}\n\n```\n{signature}\n```"

            return result

        except Exception as e:
            self.logger.error(f"Error in get_entity_signature: {str(e)}")
            return f"ERROR: {str(e)}"

    @agentc_tool()
    async def get_code_summary(
        self,
        context: 'InteractionContext',
        file_path: str,
        language: Optional[str] = None
    ) -> str:
        """
        Get a high-level summary of code structure with counts of classes, functions, and variables. 
        Quick overview without full details.
        
        Provides a quick overview of the code including counts of classes,
        functions, and variables, without detailed information about each entity.
        
        Args:
            file_path: UNC path to the source file to analyze
            language: Optional programming language override. Auto-detected if not provided.
            
        Returns:
            Markdown summary
        """
        try:
            if ace_proto is None:
                await context.send_tool_error(
                    self.name,
                    ":::warning\nIn order to use the code exploration tools, ts-tool must be installed on the system"
                )
                return "ERROR: ACE Proto (ts_tool) is not installed"

            # Read file content
            code = await self._read_file(file_path, context)

            params = {
                "code": code,
                "format": 'markdown'
            }
            if language:
                params["language"] = language

            # Call ACE Proto API
            result = ace_proto.get_code_summary(**params)

            return result

        except Exception as e:
            self.logger.error(f"Error in get_code_summary: {str(e)}")
            return f"ERROR: {str(e)}"
