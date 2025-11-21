from typing import Any, Optional, Dict, TYPE_CHECKING

from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c_tools.helpers.token_helper import is_content_too_large, token_count

from .xml_navigator import XMLNavigator

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c_tools.tools.workspace.tool import WorkspaceTools


class XmlExplorerTools(Toolset):
    """
    Enables your agent to explore, navigate, and extract data from complex XML files efficiently.
    Your agent can analyze XML structure, execute XPath queries, extract specific data sections,
    and work with large XML documents without loading them entirely into memory.
    """

    dependencies = [
        DependencySpec(package="lxml", import_name="lxml"),
    ]

    def __init__(self, **kwargs: Any):
        super().__init__(name='xml', **kwargs)

    def _get_workspace_tool(self, context: 'InteractionContext') -> Optional['WorkspaceTools']:
        """Get the workspace tool dependency."""
        return self.get_dependency_as('WorkspaceTools', WorkspaceTools, context)

    @agentc_tool()
    async def structure(
        self,
        context: 'InteractionContext',
        path: str,
        max_depth: int = 3,
        sample_count: int = 5,
        token_limit: int = 25000
    ) -> Dict[str, Any]:
        """
        Get structure information about a large XML file without loading the entire file.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file to analyze
            max_depth: Maximum depth to traverse in the XML structure (default: 3)
            sample_count: Number of sample elements to include at each level (default: 5)
            token_limit: Maximum tokens before saving to file (default: 25000)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            navigator = XMLNavigator(workspace)
            result = await navigator.get_structure(relative_path, max_depth, sample_count)

            # Check if content is too large and save to file if needed
            if is_content_too_large(content=result, context=context, max_tokens=token_limit):
                # Generate save location for large structure results
                safe_filename = relative_path.replace('/', '_').replace('\\', '_').replace('.', '_')[:50]
                filename = f"xml_structure_{safe_filename}_depth{max_depth}_samples{sample_count}.json"
                save_location = f"//{workspace.name}/xml_explorer/{filename}"

                # Save the result to file
                try:
                    await workspace_tool.write(
                        context,
                        path=save_location,
                        data=result,
                        mode='write'
                    )

                    return {
                        'success': True,
                        'message': f'Structure results too large ({token_count(content=result, context=context)} tokens), saved to file',
                        'saved_to': save_location,
                        'max_depth': max_depth,
                        'sample_count': sample_count,
                        'token_limit': token_limit
                    }
                except Exception as e:
                    return {'error': f'Failed to save large structure result: {str(e)}'}

            return result

        except Exception as e:
            return {'error': f'Failed to get XML structure: {str(e)}'}

    @agentc_tool()
    async def query(
        self,
        context: 'InteractionContext',
        path: str,
        xpath: str,
        limit: int = 10,
        token_limit: int = 25000
    ) -> Dict[str, Any]:
        """
        Execute an XPath query on an XML file using lxml and return matching elements as YAML.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file to query
            xpath: XPath query to execute
            limit: Maximum number of results to return (default: 10)
            token_limit: Maximum tokens before saving to file (default: 25000)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            navigator = XMLNavigator(workspace)
            result = await navigator.xpath_query(relative_path, xpath, limit)

            # Check if content is too large and save to file if needed
            if is_content_too_large(content=result, context=context, max_tokens=token_limit):
                # Generate save location for large query results
                safe_xpath = xpath.replace('/', '_').replace('[', '_').replace(']', '_').replace('@', 'attr_')[:50]
                filename = f"xml_query_{safe_xpath}_{limit}_results.json"
                save_location = f"//{workspace.name}/xml_explorer/{filename}"

                # Save the result to file
                try:
                    await workspace_tool.write(
                        context,
                        path=save_location,
                        data=result,
                        mode='write'
                    )

                    return {
                        'success': True,
                        'message': f'Query results too large ({token_count(content=result, context=context)} tokens), saved to file',
                        'saved_to': save_location,
                        'query': xpath,
                        'limit': limit,
                        'token_limit': token_limit
                    }
                except Exception as e:
                    return {'error': f'Failed to save large query result: {str(e)}'}

            return result

        except Exception as e:
            return {'error': f'Failed to execute XPath query: {str(e)}'}

    @agentc_tool()
    async def extract(
        self,
        context: 'InteractionContext',
        path: str,
        xpath: str,
        output_path: Optional[str] = None,
        token_limit: int = 25000
    ) -> Dict[str, Any]:
        """
        Extract a subtree from an XML file as YAML using lxml.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file to extract from
            xpath: XPath to the root element of the subtree to extract
            output_path: Optional UNC-style path to save the extracted subtree
            token_limit: Maximum tokens before saving to file (default: 25000)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        # Validate input path
        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        # Validate output path if provided
        output_relative_path = None
        output_workspace = None
        if output_path:
            if output_path.startswith('//'):
                # UNC path for output
                error, output_workspace, output_relative_path = workspace_tool.validate_and_get_workspace_path(output_path)
                if error:
                    return {'error': f'Invalid output path: {error}'}
            else:
                # Assume relative path in same workspace
                output_workspace = workspace
                output_relative_path = output_path

        try:
            navigator = XMLNavigator(workspace)
            result = await navigator.extract_subtree(relative_path, xpath, output_relative_path)

            # Check if content is too large and save to file if needed (only if no output_path was specified)
            if not output_path and is_content_too_large(content=result, context=context, max_tokens=token_limit):
                # Generate save location for large extracted subtree
                safe_xpath = xpath.replace('/', '_').replace('[', '_').replace(']', '_').replace('@', 'attr_')[:50]
                filename = f"xml_extract_{safe_xpath}_subtree.json"
                save_location = f"//{workspace.name}/xml_explorer/{filename}"

                # Save the result to file
                try:
                    await workspace_tool.write(
                        context,
                        path=save_location,
                        data=result,
                        mode='write'
                    )

                    return {
                        'success': True,
                        'message': f'Extracted subtree too large ({token_count(content=result, context=context)} tokens), saved to file',
                        'saved_to': save_location,
                        'xpath': xpath,
                        'token_limit': token_limit
                    }
                except Exception as e:
                    return {'error': f'Failed to save large extracted subtree: {str(e)}'}

            return result

        except Exception as e:
            return {'error': f'Failed to extract subtree: {str(e)}'}
