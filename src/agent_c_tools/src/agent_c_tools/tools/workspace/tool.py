import re
import json
import mimetypes
from pathlib import Path
from types import MethodType

from typing import Any, List, Tuple, Optional, Callable, Awaitable, Union, Dict, TYPE_CHECKING, Mapping

from isort.parse import file_contents

from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.models.context.base import BaseContext
from agent_c.tools.json_schema import json_schema
from agent_c.util.uncish_path import UNCishPath
from agent_c_tools.helpers.validate_kwargs import validate_required_fields
from agent_c.tools.base_workspace  import BaseWorkspace
from agent_c_tools.tools.workspace.executors.local_storage.secure_command_executor import CommandExecutionResult
from agent_c_tools.tools.workspace.executors.local_storage.media_event_helper.media_helper import MediaEventHelper
from agent_c_tools.tools.workspace.util import ReplaceStringsHelper
from agent_c_tools.tools.workspace.context import WorkspaceToolsContext

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class WorkspaceTools(Toolset):
    """
    Gives your agent comprehensive file management capabilities across multiple workspaces and storage systems.
    Your agent can read, write, search, organize files and folders, manage projects, and work with both local
    and cloud storage seamlessly using simple path-based commands.
    """
    name: str = "workspace"
    UNC_PATH_PATTERN = r'^//([^/]+)(?:/(.*))?$'

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.replace_helper = ReplaceStringsHelper()

    @classmethod
    def default_context(cls) -> Optional[BaseContext]:
        """Return the default context for this toolset."""
        return WorkspaceToolsContext()

    def add_workspace(self, workspace: BaseWorkspace) -> None:
        """Add a workspace to the list of workspaces."""
        #self.workspaces.append(workspace)
        pass

    def populate_render_variables(self, context: 'AbstractInteractionContext', data: Dict[str, Any]):
        """Populate render variables for the workspace toolset."""

        workspaces = context.chat_user.workspace_list

        if not workspaces:
            data['workspace_list']  = "No workspaces available"
            return

        allowed_spaces = context.chat_session.agent_config.prompt_metadata.get('allowed_workspaces', [])
        disallowed_spaces = context.chat_session.agent_config.prompt_metadata.get('disallowed_workspaces', [])
        if len(allowed_spaces) > 0:
            workspaces = [space for space in workspaces if space.name in allowed_spaces]

        if len(disallowed_spaces) > 0:
            workspaces = [space for space in workspaces if space.name not in disallowed_spaces]

        lines = []
        for space in workspaces:
            lines.append(f"- `{space.name}` ({space.write_status}) - {space.description}")

        data['workspace_list'] = "\n".join(lines)

    def extend_context(self, context: 'InteractionContext') -> None:
        ns = context.get_or_create_namespace("workspace_tool")

        def render_workspace_info(self: 'InteractionContext', name: Optional[str]) -> str:
            if name is None:
                name = context.chat_session.active_workspace

            workspace = context.chat_user.workspaces.get(name)
            if workspace is not None:
                return f"{workspace:md}"

            return ""

        async def render_workspace_file(self: 'InteractionContext', path: Optional[str]) -> str:
            unc_path = UNCishPath(path)
            workspace = context.chat_user.workspaces.get(unc_path.source)
            if workspace is None:
                return f'@@ERROR: No workspace found with the name: {unc_path.source} @@'

            try:
                file_content = await workspace.read_internal(unc_path.path)
                return file_content
            except Exception as e:
                return f'@@Error reading file: {str(e)} @@'

        # Attach methods to the namespace; they still have `self` as RenderContext
        ns.render_workspace_info = MethodType(render_workspace_info, context)
        ns.render_workspace_file = MethodType(render_workspace_file, context)

    async def _run_cp_or_mv(self, operation: Callable[[object, str, str], Awaitable[str]], *, src_path: str,
                            dest_path: str) -> str:
        """
        Validate UNC paths, ensure same workspace, then perform the operation.
        """
        # Validate paths
        src_error, src_workspace, src_relative_path = self.validate_and_get_workspace_path(src_path)
        if src_error:
            return json.dumps({'error': src_error})

        dest_error, dest_workspace, dest_relative_path = self.validate_and_get_workspace_path(dest_path)
        if dest_error:
            return json.dumps({'error': dest_error})

        # Same-workspace check
        if src_workspace != dest_workspace:
            error_msg = ("Cross-workspace operations are not supported. "
                         "Source and destination must be in the same workspace.")
            self.logger.error(error_msg)
            return json.dumps({'error': error_msg})

        # Do the copy or move
        return await operation(src_workspace, src_relative_path, dest_relative_path)

    def validate_and_get_workspace_path(self, unc_path: str, context: 'InteractionContext') -> Tuple[
        Optional[str], Optional[BaseWorkspace], Optional[str]]:
        """
        Validate a UNC path and return the workspace object and relative path.

        Args:
            unc_path (str): UNC-style path to validate

        Returns:
            Tuple[Optional[str], Optional[BaseWorkspace], Optional[str]]:
                - Error message (if any)
                - Workspace object (if no error)
                - Relative path (if no error)
        """
        error, workspace, relative_path = self._parse_unc_path(unc_path)
        if error:
            self.logger.error(error)
            return error, None, None

        return None, workspace, relative_path

    def workspace_for_path(self, unc_path: Union[str, UNCishPath]) -> Optional[BaseWorkspace]:
        """
        Get the workspace object for a given UNC path.

        Args:
            unc_path (Union[str, UNCishPath]): UNC-style path to get the workspace for
        Returns:
            Optional[BaseWorkspace]: The workspace object, or None if not found
        """

        if isinstance(unc_path, str):
            return self.find_workspace_by_name(UNCishPath(unc_path).source)

        return self.find_workspace_by_name(unc_path.source)

    @agentc_tool()
    async def ls(self, context: 'InteractionContext', path: str, max_tokens: int = 5000) -> str:
        """
        Lists the contents of a workspace directory.

        Args:
            path (str): UNC-style path (//WORKSPACE/path) to list contents for
            max_tokens (int): Maximum size in tokens for the response. Default is 5000.

        Returns:
            str: JSON string with the listing or an error message.
        """
        unc_path = UNCishPath(path)
        workspace = self.workspace_for_path(unc_path)

        if workspace is None:
            return f'ERROR: No workspace found with the name: {unc_path.source}'

        content = await workspace.ls(unc_path.path)
        if not isinstance(content, str):
            content = self._serialize(content)

        token_count = self._count_tokens(content, context)

        if token_count > max_tokens:
            return (f"ERROR: The content of this directory listing exceeds max_tokens limit of {max_tokens}. "
                    f"Content token count: {token_count}. You will need use a clone with a raised token limit.")

        return content

    @agentc_tool()
    async def tree(self, context: 'InteractionContext', path: str, folder_depth: int = 5,
                   file_depth: int = 3, max_tokens: int = 4000) -> str:
        """
        Retrieves a string "tree" representation of the directory structure.

        Args:
            path (str): UNC-style path (//WORKSPACE/path) to start the tree from
            folder_depth (int): Depth of folders to include in the tree
            file_depth (int): Depth of files to include in the tree
            max_tokens (int): Maximum size in tokens for the response. Default is 4000.

        Returns:
            str: string representation of the directory tree or an error message.
        """
        unc_path: UNCishPath = UNCishPath(path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {unc_path.source}'

        tree_content = await workspace.tree(unc_path.path, folder_depth, file_depth)
        token_count = self._count_tokens(tree_content, context)
        if token_count > max_tokens:
            return (f"ERROR: The content of this tree exceeds max_tokens limit of {max_tokens}. "
                    f"Content token count: {token_count}. You will need request less depth or raise the token limit.")

        return tree_content

    @agentc_tool()
    async def read(self, context: 'InteractionContext', path: str, encoding: str = 'utf-8', max_tokens: int = 25000) -> str:
        """
        Reads the contents of a text file.

        Args:
            path (str): UNC-style path (//WORKSPACE/path) to the file to read
            encoding (str): The encoding to use for reading the file, default is "utf-8"
            max_tokens (int): Maximum size in tokens for the response. Default is 25k.
        """
        unc_path: UNCishPath = UNCishPath(path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {unc_path.source}'

        try:
            file_content = await workspace.read_internal(unc_path.path, encoding)
        except Exception as e:
            return f'Error reading file: {str(e)}'

        token_count = self._count_tokens(file_content, context)
        if token_count > max_tokens:
            lines = file_content.splitlines()
            return (f"ERROR: File contents exceeds max_tokens limit of {max_tokens}. "
                    f"Current token count: {token_count}. This file has {len(lines)} lines. "
                    f"You will need to use `read_lines` (to get a subset)  or `grep` instead."
                    f"Or you can raise the token limit in select situations.")

        return file_content

    @agentc_tool()
    async def write(self, path: str, data: str, mode: str = "write", encoding: str = 'utf-8', max_tokens: int = 25000) -> str:
        """
        Writes or appends text data to a file in a workspace using UNC-style path
        Args:
            path (str): UNC-style path (//WORKSPACE/path) to the file to write
            data (str): The text data to write or append to the file
            mode (str): The writing mode, either 'write' to overwrite or 'append'
            encoding (str): The encoding to use for writing the file, default is "utf-8"
            max_tokens (int): Maximum size in tokens for the data being written. Default is 25k.

        Returns:
            str: A success or error message

        """
        unc_path: UNCishPath = UNCishPath(path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {unc_path.source}'


        return await workspace.write(unc_path.path, mode, data)

    async def internal_write_bytes(self, path: str, data: Union[str, bytes], mode: str = "write") -> str:
        """Asynchronously writes or appends binary data to a file.  This is an internal workspace function, not available to agents.

        Arguments:
            path (str): UNC-style path (//WORKSPACE/path) to the file to write
            data (Union[str, bytes]): The text or binary data to write or append to the file
            mode (str): The writing mode, either 'write' to overwrite or 'append'

        Returns:
            str: JSON string with a success message or an error message.
        """

        unc_path: UNCishPath = UNCishPath(path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(unc_path)
        if workspace is None:
            raise ValueError(f'No workspace found with the name: {unc_path.source}')

        return await workspace.write_bytes(unc_path.path, mode, data)

    @agentc_tool()
    async def cp(self, comtext: 'InteractionContext', src_path: str, dest_path: str) -> str:
        """
        Copies a file or directory from source to destination.

        Args:
            src_path (str): UNC-style path (//WORKSPACE/path) to the source
            dest_path (str): UNC-style path (//WORKSPACE/path) to the destination

        Returns:
            str: A success or error message.
        """
        src_unc_path: UNCishPath = UNCishPath(src_path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(src_unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {src_unc_path.source}'

        dest_unc_path: UNCishPath = UNCishPath(dest_path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(dest_unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {dest_unc_path.source}'

        return await self._run_cp_or_mv(
            operation=lambda workspace, source_path, destination_path: workspace.cp(source_path, destination_path),
            src_path=src_unc_path.path, dest_path=dest_unc_path.path)

    @agentc_tool()
    async def is_directory(self, comtext: 'InteractionContext', path: str) -> str:
        """
        Checks if a path is a directory.

        Args:
            path (str): UNC-style path (//WORKSPACE/path) to check

        Returns:
            str: "True", "False", or an error message.
        """
        unc_path = UNCishPath(path)

        workspace: Optional[BaseWorkspace] = self.workspace_for_path(unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {unc_path.source}'

        try:
            result = await workspace.is_directory(unc_path.path)
            return "True" if result else "False"
        except Exception as e:
            error_msg = f'Error checking if path is a directory: {e}'
            self.logger.error(error_msg)
            return error_msg

    @agentc_tool()
    async def mv(self, comtext: 'InteractionContext', src_path: str, dest_path: str) -> str:
        """
        Moves  a file or directory from source to destination.

        Args:
            src_path (str): UNC-style path (//WORKSPACE/path) to the source
            dest_path (str): UNC-style path (//WORKSPACE/path) to the destination

        Returns:
            str: A success or error message.
        """
        src_unc_path: UNCishPath = UNCishPath(src_path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(src_unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {src_unc_path.source}'

        dest_unc_path: UNCishPath = UNCishPath(dest_path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(dest_unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {dest_unc_path.source}'

        return await self._run_cp_or_mv(
            operation=lambda workspace, source_path, destination_path: workspace.mv(source_path, destination_path),
            src_path=src_unc_path.path, dest_path=dest_unc_path.path,
        )

    @agentc_tool()
    async def replace_strings(self, context: 'InteractionContext',  path: str, updates: List[Dict[str, str]], encoding: str = 'utf-8') -> str:
        """
        Using a UNC-style path, update a text file with multiple string replacements.

        Args:
            path (str): UNC-style path (//WORKSPACE/path) to the file to update
            updates (list): A list of update operations, each containing 'old_string' and 'new_string'

        Returns:
            str: YAML string with a success message or an error message.
        """
        unc_path: UNCishPath = UNCishPath(path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {unc_path.source}'


        try:
            result = await self.replace_helper.process_replace_strings(
                read_function=workspace.read_internal, write_function=workspace.write,
                path=unc_path.path, updates=updates, encoding='utf-8')

            return self._serialize(result)

        except Exception as e:
            self.logger.exception(f"Error in replace_strings operation for {unc_path}: {str(e)}")
            return f'Error in replace_strings operation: {str(e)}'

    @agentc_tool()
    async def read_lines(self, context: 'InteractionContext',  path: str, start_line: int, end_line: int,
                         include_line_numbers: bool = False, encoding: str = 'utf-8',
                         max_tokens: int = 25000) -> str:
        """
        Read a subset of lines from a text file using UNC-style path

        Args:
            path (str): UNC-style path (//WORKSPACE/path) to the file to read
            start_line (int): The 0-based index of the first line to read
            end_line (int): The 0-based index of the last line to read (inclusive)
            include_line_numbers (bool, optional): If True, includes line numbers in the output
            encoding (str): The encoding to use for reading the file, default is "utf-8"

        Returns:
            str: JSON string containing the requested lines or an error message.
        """
        unc_path: UNCishPath = UNCishPath(path)
        workspace: Optional[BaseWorkspace] = self.workspace_for_path(unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {unc_path.source}'

        try:
            # Validate line indices
            if not isinstance(start_line, int) or start_line < 0:
                return 'Error: Invalid start_line value'
            if not isinstance(end_line, int) or end_line < start_line:
                return 'Error: Invalid end_line value'

            try:
                file_content = await workspace.read_internal(unc_path.path, encoding)
            except Exception as e:
                self.logger.exception(f'Error reading file {unc_path}: {str(e)}', exc_info=True)
                return f'Error reading file: {str(e)}'

            # Split the content into lines
            lines = file_content.splitlines()

            # Check if end_line is beyond the file length
            if end_line >= len(lines):
                end_line = len(lines) - 1

            # Extract the requested subset of lines
            subset_lines = lines[start_line:end_line + 1]

            if include_line_numbers:
                # Format lines with line numbers
                formatted_lines = [f"{start_line + i}: {line}" for i, line in enumerate(subset_lines)]
                subset_content = '\n'.join(formatted_lines)
            else:
                subset_content = '\n'.join(subset_lines)

            token_count = self._count_tokens(subset_content, context)
            if token_count > max_tokens:
                return (f"ERROR: The contents of those lines exceed the  max_tokens limit of {max_tokens}. "
                        f"Content token count: {token_count}. This file has {len(lines)} lines. "
                        f"You will need read fewer lines or raise the token limit. ")

            return subset_content

        except Exception as e:
            self.logger.exception(
                f'Error reading file lines for {path}, start line {start_line}, end line {end_line},, error message: {str(e)}',
                exc_info=True)
            return f'Error reading file lines, for {path}: {str(e)}'

    @agentc_tool()
    async def inspect_code(self, context: 'InteractionContext',  path: str) -> str:
        """
        Inspects a code file and returns details about its contents and usage.

        Args:
            path (str): UNC-style path (//WORKSPACE/path) to the file to read

        Returns:
            str: A markdown overview of the code
        """
        unc_path = UNCishPath(path)

        workspace: Optional[BaseWorkspace] = self.workspace_for_path(unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {unc_path.source}'

        try:
            from ts_tool import api
            file_content = await workspace.read_internal(unc_path.path)
        except Exception as e:
            self.logger.exception(f'Error fetching file {path}: {str(e)}', exc_info=True)
            return f'Error fetching {path}: {str(e)}'

        try:
            context = api.get_code_context(file_content, format='markdown', filename=path)
        except Exception as e:
            self.logger.warning(f'Error inspecting code {path}: {str(e)}')
            return f'Error inspecting code {path}: {str(e)}'

        return context

    @agentc_tool()
    async def glob(self, context: 'InteractionContext',  path: str, recursive: bool = False,
                   include_hidden: bool = False, max_tokens: int = 4000) -> str:
        """
        Find files matching a glob pattern in a workspace. Equivalent to `glob.glob` in Python",
        
        Args:
            path (str): UNC-style path (//WORKSPACE/path) with glob pattern to find matching files
            recursive (bool): Whether to search recursively (defaults to False)
            include_hidden (bool): Whether to include hidden files (defaults to False)
            max_tokens(iny): Maximum size in tokens for the response. Default is 4000.
                
        Returns:
            str: JSON string with the list of matching files or an error message.
        """
        unc_path = UNCishPath(path)

        if not unc_path:
            return f"ERROR: `path` cannot be empty"

        workspace: Optional[BaseWorkspace] = self.workspace_for_path(unc_path)
        if workspace is None:
            return f'ERROR: No workspace found with the name: {unc_path.source}'

        try:
            # Use the workspace's glob method to find matching files
            matching_files = await workspace.glob(unc_path.path, recursive=recursive, include_hidden=include_hidden)

            # Convert the files back to UNC paths
            unc_files = [f'//{unc_path.source}/{file}' for file in matching_files]
            response = f"Found {len(unc_files)} files matching '{unc_path.path}':\n" + "\n".join(unc_files)

            token_count = self._count_tokens(response, context)
            if token_count > max_tokens:
                return (f"ERROR: Response exceeds max_tokens limit of {max_tokens}. Token count: {token_count}. "
                        f"You will need to adjust your pattern or raise the token limit")

            return response
        except Exception as e:
            self.logger.exception(f"Error during glob operation: {str(e)}", exc_info=True)
            return f'Error during glob operation: {str(e)}. This has been logged.'

    @agentc_tool()
    async def grep(self, context: 'InteractionContext',  paths: List[str], pattern: str,
                   recursive: bool = False, ignore_case: bool = False,
                   max_tokens: int = 10000) -> str:
        """
        Run `grep -n`  over files in workspaces using UNC-style path
        
        Args:
            paths (List[str]): UNC-style paths (//WORKSPACE/path) to grep, wildcards ARE supported
            pattern (str): Grep pattern to search for
            ignore_case (bool): Set to true to ignore case
            recursive (bool): Set to true to recursively search subdirectories
            max_tokens (int): Maximum size in tokens for the response. Default is 10000

        Returns:
            str: Output of grep command with line numbers.
        """
        errors = []
        queue = {}
        results = []

        for path in paths:
            unc_path = UNCishPath(path)

            workspace = self.workspace_for_path(unc_path)
            if workspace is None:
                errors.append(f'No workspace found with the name: {unc_path.source}')
                continue

            if workspace not in queue:
                queue[workspace] = []

            queue[workspace].append(unc_path.path)

        # Now process each workspace's files
        for workspace, paths in queue.items():
            try:
                # Use the workspace's grep method to search for the pattern
                result = await workspace.grep(
                    pattern=pattern,
                    file_paths=paths,
                    ignore_case=ignore_case,
                    recursive=recursive
                )
                results.append(result)

            except Exception as e:
                self.logger.exception(
                    f"Error searching files in workspace {workspace.name} with pattern '{pattern}': {str(e)}")
                results.append(f'Error searching files: {str(e)}')

        err_str = ""
        if errors:
            err_str = f"Errors:\n{"\n".join(errors)}\n\n"

        response = f"{err_str}Results:\n" + "\n".join(results)
        token_count = self._count_tokens(response, context)
        if token_count > max_tokens:
            return (f"ERROR: Match results exceed max_tokens limit of {max_tokens}. "
                    f"Results token count: {token_count} from {len(results)} results. "
                    f"You will need to adjust your pattern or raise the token limit.")

        return response

    @json_schema(
        description="Read a from the metadata for a workspace using a UNC style path. Nested paths are supported using slash notation ",
        params={
            "path": {
                "type": "string",
                "description": "UNC style path in the form of //[workspace]/meta/toplevel/subkey1/subkey2",
                "required": True
            },
            "max_tokens": {
                "type": "integer",
                "description": "Maximum size in tokens for the response.  Default is 20k.",
                "required": False
            }
        }
    )
    async def read_meta(self, context: 'InteractionContext',  **kwargs: Any) -> str:
        """
        Asynchronously reads a specific value from the workspace's metadata file.

        Args:
            **kwargs: Keyword arguments.
                path (str): The UNC path to the key to read, supports slash notation for nested keys (e.g., 'parent/child')
        Returns:
            str: The value for the specified key as a YAML formatted string or an error message.
        """
        path = kwargs.get("path")
        max_tokens = kwargs.get("max_tokens", 20000)
        error, workspace, key = self._parse_unc_path(path)
        if not key:
            key = "meta/"

        if error is not None:
            return f"error {str(error)}"

        try:
            value = await workspace.safe_metadata(key)
            if value is None:
                self.logger.warning(f"Key '{key}' not found in metadata for workspace '{workspace.name}'")

            if isinstance(value, dict) or isinstance(value, list):
                response = self._serialize(value)
                token_count = self._count_tokens(response, context)
                if token_count > max_tokens:
                    return (f"ERROR: Key content exceeds max_tokens limit of {max_tokens}. "
                            f"Content token count: {token_count}. "
                            f"You can use `get_meta_keys` to list keys in this section in order to be more precise.")

                return response

            return str(value)
        except Exception as e:
            self.logger.exception(f"Failed to read metadata {key} from workspace {workspace.name}: {str(e)}")
            return f"Failed to read metadata {key} error: {str(e)}"

    @json_schema(
        description="List the keys in a section of the metadata for a workspace using a UNC style path. Nested paths are supported using slash notation ",
        params={
            "path": {
                "type": "string",
                "description": "UNC style path in the form of //[workspace]/meta/toplevel/subkey1/subkey2",
                "required": True
            },
            "max_tokens": {
                "type": "integer",
                "description": "Maximum size in tokens for the response.  Default is 20k.",
                "required": False
            }
        }
    )
    async def get_meta_keys(self, context: 'InteractionContext', **kwargs: Any) -> str:
        """
        Asynchronously reads a specific value from the workspace's metadata file.

        Args:
            **kwargs: Keyword arguments.
                path (str): The UNC path to the key to read, supports slash notation for nested keys (e.g., 'parent/child')
        Returns:
            str: The value for the specified key as a YAML formatted string or an error message.
        """
        path = kwargs.get("path")
        max_tokens = kwargs.get("max_tokens", 20000)
        error, workspace, key = self._parse_unc_path(path)

        if error is not None:
            return f"Error: {str(error)}"

        try:
            value = await workspace.safe_metadata(key)
            if value is None:
                self.logger.warning(f"Key '{key}' not found in metadata for workspace '{workspace.name}'")
            elif isinstance(value, dict):
                response = self._serialize(list(value.keys()))
                token_count = self._count_tokens(response, context)
                if token_count > max_tokens:
                    return f"ERROR: Response exceeds max_tokens limit of {max_tokens}. Current token count: {token_count}."

                return response

            return f"'{key}' is not a dictionary it is a {type(value).__name__}."
        except Exception as e:
            self.logger.exception(f"Failed to read metadata {key} from workspace {workspace.name}: {str(e)}")
            return f"Failed to read metadata {key} error: {str(e)}"

    @json_schema(
        description="Write to a key in the metadata for a workspace using a UNC style path. Nested paths are supported using slash notation ",
        params={
            "path": {
                "type": "string",
                "description": "Name of the workspace to write metadata to",
                "required": True
            },
            "data": {
                "oneOf": [
                    {"type": "object"},
                    {
                        "type": "array",
                        "items": {
                            "oneOf": [
                                {"type": "object"},
                                {"type": "string"},
                                {"type": "number"},
                                {"type": "boolean"},
                                {"type": "null"}
                            ]
                        }
                    },
                    {"type": "string"},
                    {"type": "number"},
                    {"type": "boolean"},
                    {"type": "null"}
                ],
                "description": "The metadata to write.",
                "required": True
            }
        }
    )
    async def write_meta(self, **kwargs: Any) -> str:
        data = kwargs.get("data")
        path = kwargs.get("path")
        error, workspace, key = self._parse_unc_path(path)

        if error is not None:
            return error

        if workspace.read_only:
            return f"Workspace '{workspace.name}' is read-only"

        try:
            await workspace.safe_metadata_write(key, data)
            return f"Saved metadata to '{key}' in {workspace.name} workspace."
        except Exception as e:
            return f"Failed to write metadata to '{key}' in {workspace.name} workspace: {str(e)}"

    @json_schema(
        description="Set a workspace as the active workspace for this chat session",
        params={
            "workspace_name": {
                "type": "string",
                "description": "Name of the workspace to make the active workspace",
                "required": True
            }
        }
    )
    async def set_active(self, context: 'InteractionContext', **kwargs: Any) -> str:
        workspace_name = kwargs.get("workspace_name")
        if workspace_name in context.chat_user.workspaces:
            context.chat_session.metadata['active_workspace'] = workspace_name
            await context.n ['bridge'].send_system_message(f"Active workspace set to {workspace_name}", severity="info")
            return f"Workspace '{workspace_name}' is now the active workspace for this chat session."

        return f"ERROR: Workspace '{workspace_name}' not found."


    @json_schema(
        description="Send a render media event to the UI to display file content from the workspace. "
                    "Supports images, text, code, markdown, and HTML files. Use this when a user asks you to show them a file in the workspace.",
        params={
            "path": {
                "type": "string",
                "description": "UNC-style workspace path (//WORKSPACE/path/to/file.ext)",
                "required": True
            },
            "mime_type": {
                "type": "string",
                "description": "Optional MIME type override (e.g., 'image/png', 'text/markdown'). "
                               "If not provided, will be detected from file extension.",
                "required": False
            },
            "start_line": {
                "type": "integer",
                "description": "Optional 0-based starting line for text files (inclusive)",
                "required": False
            },
            "end_line": {
                "type": "integer",
                "description": "Optional 0-based ending line for text files (inclusive)",
                "required": False
            }
        }
    )
    async def render_media(self, context: 'InteractionContext',  **kwargs: Any) -> str:
        """Render file content from workspace to the UI.
        
        Args:
            path (str): UNC-style workspace path
            mime_type (str, optional): MIME type override
            start_line (int, optional): Starting line for partial rendering
            end_line (int, optional): Ending line for partial rendering
            
        Returns:
            str: Success message or error description
        """
        unc_path = kwargs.get('path', '')
        mime_type_override = kwargs.get('mime_type')
        start_line = kwargs.get('start_line')
        end_line = kwargs.get('end_line')

        
        # Validate path
        error, workspace, relative_path = self.validate_and_get_workspace_path(unc_path)
        if error:
            return f"ERROR: {error}"
        
        # Get file extension for mime type detection
        file_path = Path(relative_path)
        file_extension = file_path.suffix.lower()

        # Determine mime type
        if mime_type_override:
            mime_type = mime_type_override
        else:
            mime_type = self._detect_mime_type(file_extension)
            if not mime_type:
                return (f"ERROR: Could not determine MIME type for file extension '{file_extension}'. "
                        f"Please specify a mime_type parameter.")
        
        try:
            # Determine if this is a binary or text file
            is_binary = self._is_binary_mime_type(mime_type)
            
            if is_binary:
                # Handle binary files (mainly images)
                if start_line is not None or end_line is not None:
                    return "ERROR: start_line and end_line are not supported for binary files"
                
                content_bytes = await workspace.read_bytes_internal(relative_path)
                
                await self._raise_render_media(context=context, content_bytes=content_bytes, content_type=mime_type,
                                               file_name=unc_path, sent_by_class="render_media" )
                
                return f"Successfully rendered {mime_type} file: {unc_path}"
            
            else:
                # Handle text files
                file_content = await workspace.read_internal(relative_path, encoding='utf-8')
                
                # Handle line ranges if specified
                if start_line is not None or end_line is not None:
                    lines = file_content.splitlines()
                    start = start_line if start_line is not None else 0
                    end = end_line + 1 if end_line is not None else len(lines)
                    
                    # Validate line indices
                    if start < 0 or start >= len(lines):
                        return f"ERROR: start_line {start} is out of range (file has {len(lines)} lines)"

                    if end < start:
                        return f"ERROR: end_line {end_line} must be greater than or equal to start_line {start_line}"

                    
                    file_content = '\n'.join(lines[start:end])
                
                # Format content based on mime type
                formatted_content = self._format_text_content(file_content, mime_type, file_extension, unc_path)
                
                # Determine final content type
                final_mime_type = "text/markdown" if mime_type != "text/html" else "text/html"
                
                await self._raise_render_media(context=context, content_type=final_mime_type, file_name=unc_path, sent_by_function="render_media")
                
                line_info = ""
                if start_line is not None or end_line is not None:
                    line_info = f" (lines {start_line or 0}-{end_line or 'end'})"
                
                return f"Successfully rendered {mime_type} file: {unc_path}{line_info}"
                
        except Exception as e:
            self.logger.exception(f"Error rendering media for {unc_path}: {str(e)}")
            return f"ERROR: Failed to render file {unc_path}: {str(e)}"
    
    def _detect_mime_type(self, file_extension: str) -> Optional[str]:
        """Detect MIME type from file extension.
        
        Args:
            file_extension: File extension including the dot (e.g., '.py', '.png')
            
        Returns:
            MIME type string or None if not detected
        """
        # Common mappings for better detection
        extension_map = {
            # Images
            '.png': 'image/png',
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.gif': 'image/gif',
            '.bmp': 'image/bmp',
            '.webp': 'image/webp',
            '.svg': 'image/svg+xml',
            '.ico': 'image/x-icon',
            
            # Text/Code
            '.py': 'text/x-python',
            '.js': 'text/javascript',
            '.ts': 'text/typescript',
            '.jsx': 'text/jsx',
            '.tsx': 'text/tsx',
            '.html': 'text/html',
            '.htm': 'text/html',
            '.css': 'text/css',
            '.json': 'application/json',
            '.xml': 'application/xml',
            '.yaml': 'text/yaml',
            '.yml': 'text/yaml',
            '.md': 'text/markdown',
            '.txt': 'text/plain',
            '.sh': 'text/x-shellscript',
            '.bash': 'text/x-shellscript',
            '.c': 'text/x-c',
            '.cpp': 'text/x-c++',
            '.h': 'text/x-c',
            '.java': 'text/x-java',
            '.cs': 'text/x-csharp',
            '.go': 'text/x-go',
            '.rs': 'text/x-rust',
            '.php': 'text/x-php',
            '.rb': 'text/x-ruby',
            '.sql': 'text/x-sql',
        }
        
        # Try our custom map first
        if file_extension in extension_map:
            return extension_map[file_extension]
        
        # Fall back to mimetypes library
        mime_type, _ = mimetypes.guess_type(f"file{file_extension}")
        return mime_type
    
    def _is_binary_mime_type(self, mime_type: str) -> bool:
        """Check if a MIME type represents binary content.
        
        Args:
            mime_type: MIME type string
            
        Returns:
            True if binary, False if text
        """
        binary_prefixes = ['image/', 'video/', 'audio/', 'application/octet-stream']
        return any(mime_type.startswith(prefix) for prefix in binary_prefixes)
    
    def _format_text_content(self, content: str, mime_type: str, file_extension: str, unc_path: str) -> str:
        """Format text content for display.
        
        Args:
            content: The file content
            mime_type: The MIME type of the file
            file_extension: The file extension
            unc_path: The UNC path of the file (for reference)
        Returns:
            Formatted content string
        """
        # Markdown files pass through as-is
        if mime_type == 'text/markdown':
            return content
        
        # HTML files pass through as-is
        if mime_type == 'text/html':
            return content
        
        # Get language identifier for code blocks
        language = self._get_language_identifier(file_extension, mime_type)
        
        # Wrap in code block with language specifier
        if language:
            return f"**{unc_path}:**\n```{language}\n{content}\n```"
        else:
            # Plain text in code block
            return f"**{unc_path}:**```\n{content}\n```"
    
    def _get_language_identifier(self, file_extension: str, mime_type: str) -> str:
        """Get the language identifier for markdown code blocks.
        
        Args:
            file_extension: File extension including dot
            mime_type: MIME type of the file
            
        Returns:
            Language identifier string (e.g., 'python', 'javascript')
        """
        # Map extensions to markdown language identifiers
        language_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.jsx': 'jsx',
            '.tsx': 'tsx',
            '.html': 'html',
            '.htm': 'html',
            '.css': 'css',
            '.json': 'json',
            '.xml': 'xml',
            '.yaml': 'yaml',
            '.yml': 'yaml',
            '.sh': 'bash',
            '.bash': 'bash',
            '.c': 'c',
            '.cpp': 'cpp',
            '.h': 'c',
            '.java': 'java',
            '.cs': 'csharp',
            '.go': 'go',
            '.rs': 'rust',
            '.php': 'php',
            '.rb': 'ruby',
            '.sql': 'sql',
        }
        
        return language_map.get(file_extension, '')


    async def run_command(self, **kwargs: Any) -> str:
        """Run an os level command over files in workspaces using an UNC-style path.

        Args:
            **kwargs: Keyword arguments.
                path (list): UNC-style paths (//WORKSPACE/path) to grep
                command (str): Grep pattern to search for
                max_tokens (integer): max tokens to return to the agent
                suppress_success_output: Optional[bool] = None # if true, shorten successful response to optimize tokens
        Returns:
            str: output of the command.
        """
        unc_path = kwargs.get('path')
        tool_context = kwargs.get("tool_context", {})
        max_tokens = kwargs.get("max_tokens", 1000)
        command = kwargs.get('command', '').strip()
        timeout: Optional[int] = kwargs.get('timeout', None)
        suppress_success_output: Optional[bool] = kwargs.get('suppress_success_output', None)

        # validate required fields exist
        success, message = validate_required_fields(kwargs=kwargs, required_fields=['command', 'path'])

        if not success:
            return message

        # Ensure workspace path is valid and get relative path
        # for Joe: this converts the UNC path to a workspace object and the relative path inside that workspace
        # so \\ALPHA\project\readme.md becomes (Workspace('ALPHA'), 'project/readme.md')
        err, workspace, rel_path = self.validate_and_get_workspace_path(unc_path)

        if err:
            return f"ERROR: {err}"

        if not workspace or not hasattr(workspace, 'run_command'):
            return f"ERROR: Workspace: {workspace.name if workspace else 'None'} does not support OS level run commands"

        try:
            # Get OS absolute path
            abs_path = workspace.full_path(rel_path or "", mkdirs=False)  # validated + normalized
            if not abs_path:
                return f"Invalid path: {rel_path!r}"
        except Exception as e:
            return f"Failed to resolve path: {e}"

        # pass command to underlying workspace run_command method, e.g. LocalWorkspace
        result: CommandExecutionResult = await workspace.run_command(command=command,
                                                                     working_directory=abs_path,
                                                                     timeout=timeout,
                                                                     suppress_success_output=suppress_success_output)

        # Create UI message
        html_content = await MediaEventHelper.stdout_html(result.to_dict())
        await self._raise_render_media(
            sent_by_class=workspace.__class__.__name__,
            sent_by_function='execute_command',
            content_type="text/html",
            content=html_content,
            tool_context=tool_context
        )

        # Trim response to max tokens back to LLM in a smart way if agent_runtime and count_token function exists
        counter = tool_context.get("agent_runtime").count_tokens if tool_context else None
        return result.to_yaml_capped(max_tokens, counter) if counter else result.to_yaml()


Toolset.register(WorkspaceTools)
