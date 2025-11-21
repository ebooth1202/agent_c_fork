from typing import Any, Optional, Dict, TYPE_CHECKING

from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

from .xml_editor import XMLEditor

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c_tools.tools.workspace.tool import WorkspaceTools


class XmlEditorTools(Toolset):
    """
    Enables your agent to modify, edit, and manipulate XML files with full CRUD operations.
    Your agent can add/remove/replace elements, manage attributes, modify text content,
    handle namespaces, and manage comments. All operations support preview mode and
    automatic backup creation for safe editing.
    """

    dependencies = [
        DependencySpec(package="lxml", import_name="lxml"),
    ]

    def __init__(self, **kwargs: Any):
        super().__init__(name='xml_editor', **kwargs)

    def _get_workspace_tool(self, context: 'InteractionContext') -> Optional['WorkspaceTools']:
        """Get the workspace tool dependency."""
        return self.get_dependency_as('WorkspaceTools', WorkspaceTools, context)

    @agentc_tool()
    async def backup(self, context: 'InteractionContext', path: str) -> Dict[str, Any]:
        """
        Create a backup of an XML file before making modifications.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file to backup
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.create_backup(relative_path)
        except Exception as e:
            return {'error': f'Failed to create backup: {str(e)}'}

    @agentc_tool()
    async def validate(self, context: 'InteractionContext', path: str) -> Dict[str, Any]:
        """
        Validate that an XML file is well-formed.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file to validate
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.validate_xml(relative_path)
        except Exception as e:
            return {'error': f'Failed to validate XML: {str(e)}'}

    @agentc_tool()
    async def add_element(
        self,
        context: 'InteractionContext',
        path: str,
        parent_xpath: str,
        element_name: str,
        attributes: Optional[Dict[str, str]] = None,
        text: Optional[str] = None,
        namespace: Optional[str] = None,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Add a new element to an XML file at a specified location.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            parent_xpath: XPath to the parent element where the new element will be added
            element_name: Name/tag of the new element to add
            attributes: Optional dictionary of attributes for the new element
            text: Optional text content for the new element
            namespace: Optional namespace URI for the new element
            preview: If true, show what would change without applying (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.add_element(
                relative_path,
                parent_xpath,
                element_name,
                attributes=attributes,
                text=text,
                namespace=namespace,
                preview=preview
            )
        except Exception as e:
            return {'error': f'Failed to add element: {str(e)}'}

    @agentc_tool()
    async def remove_element(
        self,
        context: 'InteractionContext',
        path: str,
        xpath: str,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Remove element(s) from an XML file.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            xpath: XPath to the element(s) to remove
            preview: If true, show what would be removed without actually removing (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.remove_element(relative_path, xpath, preview=preview)
        except Exception as e:
            return {'error': f'Failed to remove element: {str(e)}'}

    @agentc_tool()
    async def replace_element(
        self,
        context: 'InteractionContext',
        path: str,
        xpath: str,
        new_element_name: str,
        attributes: Optional[Dict[str, str]] = None,
        text: Optional[str] = None,
        preserve_children: bool = True,
        namespace: Optional[str] = None,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Replace existing element(s) with new element(s) in an XML file.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            xpath: XPath to the element(s) to replace
            new_element_name: Name/tag of the replacement element
            attributes: Optional dictionary of attributes for the new element
            text: Optional text content for the new element
            preserve_children: If true, copy children from old element to new element (default: true)
            namespace: Optional namespace URI for the new element
            preview: If true, show what would change without applying (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.replace_element(
                relative_path,
                xpath,
                new_element_name,
                attributes=attributes,
                text=text,
                preserve_children=preserve_children,
                namespace=namespace,
                preview=preview
            )
        except Exception as e:
            return {'error': f'Failed to replace element: {str(e)}'}

    @agentc_tool()
    async def insert_at_position(
        self,
        context: 'InteractionContext',
        path: str,
        reference_xpath: str,
        element_name: str,
        position: str = 'after',
        attributes: Optional[Dict[str, str]] = None,
        text: Optional[str] = None,
        namespace: Optional[str] = None,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Insert a new element before or after a reference element.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            reference_xpath: XPath to the reference element
            element_name: Name/tag of the new element to insert
            position: Where to insert: "before" or "after" (default: "after")
            attributes: Optional dictionary of attributes for the new element
            text: Optional text content for the new element
            namespace: Optional namespace URI for the new element
            preview: If true, show what would change without applying (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.insert_at_position(
                relative_path,
                reference_xpath,
                element_name,
                position=position,
                attributes=attributes,
                text=text,
                namespace=namespace,
                preview=preview
            )
        except Exception as e:
            return {'error': f'Failed to insert element: {str(e)}'}

    @agentc_tool()
    async def set_attribute(
        self,
        context: 'InteractionContext',
        path: str,
        xpath: str,
        attribute_name: str,
        attribute_value: str,
        namespace: Optional[str] = None,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Set or update an attribute on element(s) in an XML file.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            xpath: XPath to the element(s) to modify
            attribute_name: Name of the attribute to set
            attribute_value: Value to set for the attribute
            namespace: Optional namespace URI for the attribute
            preview: If true, show what would change without applying (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.set_attribute(
                relative_path,
                xpath,
                attribute_name,
                attribute_value,
                namespace=namespace,
                preview=preview
            )
        except Exception as e:
            return {'error': f'Failed to set attribute: {str(e)}'}

    @agentc_tool()
    async def remove_attribute(
        self,
        context: 'InteractionContext',
        path: str,
        xpath: str,
        attribute_name: str,
        namespace: Optional[str] = None,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Remove an attribute from element(s) in an XML file.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            xpath: XPath to the element(s) to modify
            attribute_name: Name of the attribute to remove
            namespace: Optional namespace URI for the attribute
            preview: If true, show what would be removed without actually removing (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.remove_attribute(
                relative_path,
                xpath,
                attribute_name,
                namespace=namespace,
                preview=preview
            )
        except Exception as e:
            return {'error': f'Failed to remove attribute: {str(e)}'}

    @agentc_tool()
    async def set_text(
        self,
        context: 'InteractionContext',
        path: str,
        xpath: str,
        text_content: str,
        append: bool = False,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Set or append text content to element(s) in an XML file.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            xpath: XPath to the element(s) to modify
            text_content: Text content to set or append
            append: If true, append to existing text; if false, replace text (default: false)
            preview: If true, show what would change without applying (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.set_text(
                relative_path,
                xpath,
                text_content,
                append=append,
                preview=preview
            )
        except Exception as e:
            return {'error': f'Failed to set text: {str(e)}'}

    @agentc_tool()
    async def add_namespace(
        self,
        context: 'InteractionContext',
        path: str,
        prefix: str,
        uri: str,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Add a namespace declaration to the root element of an XML file.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            prefix: Namespace prefix (use empty string for default namespace)
            uri: Namespace URI
            preview: If true, show what would change without applying (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.add_namespace(relative_path, prefix, uri, preview=preview)
        except Exception as e:
            return {'error': f'Failed to add namespace: {str(e)}'}

    @agentc_tool()
    async def set_namespace(
        self,
        context: 'InteractionContext',
        path: str,
        xpath: str,
        namespace_uri: str,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Set the namespace of existing element(s) in an XML file.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            xpath: XPath to the element(s) to modify
            namespace_uri: Namespace URI to apply to the element
            preview: If true, show what would change without applying (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.set_namespace(
                relative_path,
                xpath,
                namespace_uri,
                preview=preview
            )
        except Exception as e:
            return {'error': f'Failed to set namespace: {str(e)}'}

    @agentc_tool()
    async def add_comment(
        self,
        context: 'InteractionContext',
        path: str,
        parent_xpath: str,
        comment_text: str,
        position: str = 'append',
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Add a comment to an XML file at a specified location.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            parent_xpath: XPath to the parent element where comment will be added
            comment_text: Text content of the comment
            position: Where to add: "append", "prepend", or "before" (default: "append")
            preview: If true, show what would change without applying (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.add_comment(
                relative_path,
                parent_xpath,
                comment_text,
                position=position,
                preview=preview
            )
        except Exception as e:
            return {'error': f'Failed to add comment: {str(e)}'}

    @agentc_tool()
    async def remove_comment(
        self,
        context: 'InteractionContext',
        path: str,
        xpath: str,
        preview: bool = False
    ) -> Dict[str, Any]:
        """
        Remove comment(s) from an XML file.

        Args:
            path: UNC-style path (//WORKSPACE/path) to the XML file
            xpath: XPath to the comment(s) to remove (use comment() function, e.g., "//comment()[contains(., 'text')]")
            preview: If true, show what would be removed without actually removing (default: false)
        """
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {'error': 'Workspace tool not available'}

        error, workspace, relative_path = workspace_tool.validate_and_get_workspace_path(path)
        if error:
            return {'error': error}

        try:
            editor = XMLEditor(workspace)
            return await editor.remove_comment(relative_path, xpath, preview=preview)
        except Exception as e:
            return {'error': f'Failed to remove comment: {str(e)}'}
