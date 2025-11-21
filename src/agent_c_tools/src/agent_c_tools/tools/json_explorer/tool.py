"""JSON Explorer Tools - Toolset for navigating and querying JSON files."""

from typing import Any, Optional, List, Dict, TYPE_CHECKING

from agent_c.tools.tool_set import Toolset
from agent_c.tools import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c.tools.base_workspace import WorkspacePath

from .json_navigator import JSONNavigator

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c_tools.tools.workspace.tool import WorkspaceTools


class JsonExplorerTools(Toolset):
    """
    Enables your agent to explore, navigate, and extract data from JSON files efficiently.
    Your agent can analyze JSON structure, execute JSONPath queries, extract specific data sections
    with depth control, and work with JSON documents of any structure or depth.
    """

    dependencies = [
        DependencySpec(package="jsonpath-ng", import_name="jsonpath_ng", spec=">=1.5.0"),
        DependencySpec(package="PyYAML", import_name="yaml", spec=">=6.0")
    ]

    def __init__(self, **kwargs: Any):
        super().__init__(name='json_explorer', **kwargs)

    @agentc_tool()
    async def structure(
        self,
        context: 'InteractionContext',
        path: str,
        max_depth: int = 3,
        sample_count: int = 5,
        token_limit: int = 25000
    ) -> Any:
        """
        Get a structural overview of a JSON file showing its schema and structure.
        
        Args:
            path: UNC-style path (//WORKSPACE/path) to the JSON file
            max_depth: Maximum depth to traverse in the JSON structure (default: 3)
            sample_count: Number of sample elements to include at each level (default: 5)
            token_limit: Maximum tokens before saving to file (default: 25000)
        """
        ws_path = WorkspacePath(path, context)
        if ws_path.error_message is not None:
            return ws_path.error_message

        navigator = JSONNavigator(ws_path.workspace)
        result = await navigator.get_structure(ws_path.path, max_depth, sample_count)

        # Check if it's an error
        if isinstance(result, dict) and 'error' in result:
            return result['error']

        # Check if content is too large and save to file if needed
        result_str = self._serialize(result)
        token_count = self._count_tokens(result_str, context)

        if token_count > token_limit:
            # Generate save location for large structure results
            safe_filename = ws_path.path.replace('/', '_').replace('\\', '_').replace('.', '_')[:50]
            filename = f"json_structure_{safe_filename}_depth{max_depth}_samples{sample_count}.json"
            save_location = f"//{ws_path.source}/.scratch/json_explorer/{filename}"

            # Save the result to file
            workspace_tool = self.get_dependency_as('WorkspaceTools', WorkspaceTools, context)
            try:
                await workspace_tool.write(
                    context=context,
                    path=save_location,
                    data=result_str,
                    mode='write'
                )

                return {
                    'success': True,
                    'message': f'Structure results too large ({token_count} tokens), saved to file',
                    'saved_to': save_location,
                    'max_depth': max_depth,
                    'sample_count': sample_count,
                    'token_limit': token_limit
                }
            except Exception as e:
                return f"ERROR: Failed to save large structure result: {str(e)}"

        return result

    @agentc_tool()
    async def query(
        self,
        context: 'InteractionContext',
        path: str,
        jsonpath: str,
        limit: int = 10,
        token_limit: int = 25000
    ) -> Any:
        """
        Execute a JSONPath query on a JSON file and return matching elements.
        
        Args:
            path: UNC-style path (//WORKSPACE/path) to the JSON file
            jsonpath: JSONPath query to execute (e.g., "$.users[*].name" or "$.data.items[0]")
            limit: Maximum number of results to return (default: 10)
            token_limit: Maximum tokens before saving to file (default: 25000)
        """
        ws_path = WorkspacePath(path, context)
        if ws_path.error_message is not None:
            return ws_path.error_message

        navigator = JSONNavigator(ws_path.workspace)
        result = await navigator.jsonpath_query(ws_path.path, jsonpath, limit)

        # Check if it's an error
        if isinstance(result, dict) and 'error' in result:
            return result['error']

        # Check if content is too large and save to file if needed
        result_str = self._serialize(result)
        token_count = self._count_tokens(result_str, context)

        if token_count > token_limit:
            # Generate save location for large query results
            safe_jsonpath = jsonpath.replace('$', 'root').replace('.', '_').replace('[', '_').replace(']', '_')[:50]
            filename = f"json_query_{safe_jsonpath}_{limit}_results.json"
            save_location = f"//{ws_path.source}/.scratch/json_explorer/{filename}"

            # Save the result to file
            workspace_tool = self.get_dependency_as('WorkspaceTools', WorkspaceTools, context)
            try:
                await workspace_tool.write(
                    context=context,
                    path=save_location,
                    data=result_str,
                    mode='write'
                )

                return {
                    'success': True,
                    'message': f'Query results too large ({token_count} tokens), saved to file',
                    'saved_to': save_location,
                    'query': jsonpath,
                    'limit': limit,
                    'token_limit': token_limit
                }
            except Exception as e:
                return f"ERROR: Failed to save large query result: {str(e)}"

        return result

    @agentc_tool()
    async def extract(
        self,
        context: 'InteractionContext',
        path: str,
        jsonpath: str,
        max_depth: Optional[int] = None,
        output_path: Optional[str] = None,
        token_limit: int = 25000
    ) -> Any:
        """
        Extract a subtree from a JSON file with depth control.
        
        Args:
            path: UNC-style path (//WORKSPACE/path) to the JSON file
            jsonpath: JSONPath to the root of the subtree to extract (e.g., "$.users[0]" or "$.config")
            max_depth: Maximum depth to include - None/omit = unlimited, 0 = just the node, 1 = node + immediate children
            output_path: Optional UNC-style path to save the extracted subtree
            token_limit: Maximum tokens before saving to file (default: 25000)
        """
        ws_path = WorkspacePath(path, context)
        if ws_path.error_message is not None:
            return ws_path.error_message

        # Validate output path if provided
        output_ws_path = None
        if output_path:
            output_ws_path = WorkspacePath(output_path, context)
            if output_ws_path.error_message is not None:
                return f"Invalid output path: {output_ws_path.error_message}"

        navigator = JSONNavigator(ws_path.workspace)
        result = await navigator.extract_subtree(
            ws_path.path,
            jsonpath,
            max_depth,
            output_ws_path.path if output_ws_path else None
        )

        # Check if it's an error
        if isinstance(result, dict) and 'error' in result:
            return result['error']

        # If output_path was specified, result is a status message
        if output_path:
            return result

        # Check if content is too large and save to file if needed
        result_str = self._serialize(result)
        token_count = self._count_tokens(result_str, context)

        if token_count > token_limit:
            # Generate save location for large extracted subtree
            safe_jsonpath = jsonpath.replace('$', 'root').replace('.', '_').replace('[', '_').replace(']', '_')[:50]
            depth_str = f"depth{max_depth}" if max_depth is not None else "unlimited"
            filename = f"json_extract_{safe_jsonpath}_{depth_str}.yaml"
            save_location = f"//{ws_path.source}/.scratch/json_explorer/{filename}"

            # Save the result to file
            workspace_tool = self.get_dependency_as('WorkspaceTools', WorkspaceTools, context)
            try:
                await workspace_tool.write(
                    context=context,
                    path=save_location,
                    data=result_str,
                    mode='write'
                )

                return {
                    'success': True,
                    'message': f'Extracted subtree too large ({token_count} tokens), saved to file',
                    'saved_to': save_location,
                    'jsonpath': jsonpath,
                    'max_depth': max_depth if max_depth is not None else 'unlimited',
                    'token_limit': token_limit
                }
            except Exception as e:
                return f"ERROR: Failed to save large extracted subtree: {str(e)}"

        return result

    @agentc_tool()
    async def get_value(
        self,
        context: 'InteractionContext',
        path: str,
        jsonpath: str
    ) -> Any:
        """
        Get a simple value at a specific JSONPath location.
        
        Args:
            path: UNC-style path (//WORKSPACE/path) to the JSON file
            jsonpath: JSONPath to the value (e.g., "$.config.timeout" or "$.users[0].name")
        """
        ws_path = WorkspacePath(path, context)
        if ws_path.error_message is not None:
            return ws_path.error_message

        navigator = JSONNavigator(ws_path.workspace)
        result = await navigator.get_value(ws_path.path, jsonpath)

        # Check if it's an error
        if isinstance(result, dict) and 'error' in result:
            return result['error']

        return result
