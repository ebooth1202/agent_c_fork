from typing import Any, Dict, List, Optional, cast
from datetime import datetime

from agent_c.tools.tool_source import ToolSource
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.interfaces.interaction_context import AbstractInteractionContext
from agent_c_tools.tools.workspace_sequential_thinking.models import (
    ThoughtModel, ThoughtBranchModel, SequentialThinkingModel
)
from agent_c_tools.tools.workspace.tool import WorkspaceTools


class WorkspaceSequentialThinkingTools(ToolSource):
    """
    WorkspaceSequentialThinkingTools provides methods for structured thinking through complex problems
    using the metadata of a workspace for persistent storage.
    """

    def __init__(self, **kwargs: Any):
        super().__init__(name='wst', **kwargs)
    
    def _parse_thinking_path(self, thinking_path: str) -> tuple[str, str]:
        """Parse a thinking path into workspace name and thinking ID."""
        if not thinking_path.startswith("//"):
            raise ValueError(f"Invalid thinking path format: {thinking_path}. Must start with //")
        
        parts = thinking_path.split("/")
        if len(parts) < 3:
            raise ValueError(f"Invalid thinking path format: {thinking_path}. Format should be //workspace/thinking_id")
        
        workspace_name = parts[2]
        thinking_id = "/".join(parts[3:]) if len(parts) > 3 else "default"
        
        return workspace_name, thinking_id
    
    async def _get_thinking_meta(self, workspace_name: str, context: AbstractInteractionContext) -> Dict[str, Any]:
        """Get the sequential thinking metadata dictionary for a workspace."""
        workspace_tool = self.get_dependency_as("WorkspaceTools", WorkspaceTools, context)
        if not workspace_tool:
            raise RuntimeError("WorkspaceTools not available")
        
        thinking_meta = await workspace_tool.read_meta_value(workspace=workspace_name, key="_sequential_thinking")
        return thinking_meta or {}
    
    async def _save_thinking_meta(self, workspace_name: str, thinking_meta: Dict[str, Any], context: AbstractInteractionContext) -> None:
        """Save the sequential thinking metadata dictionary for a workspace."""
        workspace_tool = self.get_dependency_as("WorkspaceTools", WorkspaceTools, context)
        if not workspace_tool:
            raise RuntimeError("WorkspaceTools not available")
        
        await workspace_tool.write_meta_value(workspace=workspace_name, key="_sequential_thinking", value=thinking_meta)
    
    async def _get_thinking(self, thinking_path: str, context: AbstractInteractionContext) -> Optional[SequentialThinkingModel]:
        """Get a sequential thinking process by its path."""
        workspace_name, thinking_id = self._parse_thinking_path(thinking_path)
        thinking_meta = await self._get_thinking_meta(workspace_name, context)
        
        if thinking_id not in thinking_meta:
            return None
        
        # Convert the JSON dict back to a SequentialThinkingModel
        try:
            return SequentialThinkingModel.model_validate(thinking_meta[thinking_id])
        except Exception as e:
            self._log.error(f"Error deserializing sequential thinking: {e}")
            return None
    
    async def _save_thinking(self, thinking_path: str, thinking: SequentialThinkingModel, context: AbstractInteractionContext) -> None:
        """Save a sequential thinking process to its path."""
        workspace_name, thinking_id = self._parse_thinking_path(thinking_path)
        thinking_meta = await self._get_thinking_meta(workspace_name, context)
        
        # Update the updated_at timestamp
        thinking.updated_at = datetime.now()
        
        # Convert the SequentialThinkingModel to a dict for storage
        thinking_meta[thinking_id] = thinking.model_dump()
        await self._save_thinking_meta(workspace_name, thinking_meta, context)
    
    def _format_thought(self, thought: ThoughtModel) -> str:
        """Format a thought for display."""
        context = ""
        
        if thought.is_revision:
            prefix = "🔄 Revision"
            context = f" (revising thought {thought.revises_thought})"
        elif thought.branch_from_thought:
            prefix = "🌿 Branch"
            context = f" (from thought {thought.branch_from_thought}, ID: {thought.branch_id})"
        else:
            prefix = "💭 Thought"
        
        header = f"{prefix} {thought.thought_number}/{thought.total_thoughts}{context}"
        return header + "\n" + thought.thought
    
    @agentc_tool()
    async def create_thinking(
        self,
        context: AbstractInteractionContext,
        thinking_path: str,
        title: str,
        description: str = ""
    ) -> Dict[str, Any]:
        """
        Create a new sequential thinking process in a workspace.
        
        Args:
            thinking_path: Path to the thinking process in the format //workspace/thinking_id
            title: Title of the sequential thinking process
            description: Description of the sequential thinking process
        """
        try:
            workspace_name, thinking_id = self._parse_thinking_path(thinking_path)
            thinking_meta = await self._get_thinking_meta(workspace_name, context)
            
            if thinking_id in thinking_meta:
                return {
                    "success": False,
                    "error": f"Sequential thinking process with ID '{thinking_id}' already exists"
                }
            
            new_thinking = SequentialThinkingModel(title=title, description=description)
            await self._save_thinking(thinking_path, new_thinking, context)
            
            return {
                "success": True,
                "thinking": new_thinking.model_dump()
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @agentc_tool()
    async def list_thinking(
        self,
        context: AbstractInteractionContext,
        workspace: str
    ) -> Dict[str, Any]:
        """
        List all sequential thinking processes in a workspace.
        
        Args:
            workspace: Name of the workspace
        """
        try:
            thinking_meta = await self._get_thinking_meta(workspace, context)
            
            thinking_list = []
            for thinking_id, thinking_data in thinking_meta.items():
                thinking_list.append({
                    "id": thinking_id,
                    "title": thinking_data.get("title", ""),
                    "description": thinking_data.get("description", ""),
                    "created_at": thinking_data.get("created_at", ""),
                    "updated_at": thinking_data.get("updated_at", ""),
                    "thought_count": len(thinking_data.get("thought_history", []))
                })
            
            return {
                "success": True,
                "thinking_processes": thinking_list
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @agentc_tool()
    async def get_thinking(
        self,
        context: AbstractInteractionContext,
        thinking_path: str
    ) -> Dict[str, Any]:
        """
        Get details of a sequential thinking process.
        
        Args:
            thinking_path: Path to the thinking process in the format //workspace/thinking_id
        """
        try:
            thinking = await self._get_thinking(thinking_path, context)
            
            if not thinking:
                return {
                    "success": False,
                    "error": f"Sequential thinking process not found at path: {thinking_path}"
                }
            
            return {
                "success": True,
                "thinking": thinking.model_dump()
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @agentc_tool()
    async def add_thought(
        self,
        context: AbstractInteractionContext,
        thinking_path: str,
        thought: str,
        thought_number: int,
        total_thoughts: int,
        next_thought_needed: bool,
        is_revision: bool = False,
        revises_thought: Optional[int] = None,
        branch_from_thought: Optional[int] = None,
        branch_id: Optional[str] = None,
        needs_more_thoughts: bool = False
    ) -> Dict[str, Any]:
        """
        Add a thought to a sequential thinking process.
        
        Args:
            thinking_path: Path to the thinking process in the format //workspace/thinking_id
            thought: The content of the thought
            thought_number: The number of this thought in the sequence
            total_thoughts: The estimated total number of thoughts
            next_thought_needed: Whether another thought is needed
            is_revision: Whether this thought revises a previous thought
            revises_thought: The thought number being revised (if is_revision is true)
            branch_from_thought: The thought number to branch from (if creating a new branch)
            branch_id: The ID of the branch (if part of a branch)
            needs_more_thoughts: Whether more thoughts are needed despite reaching the estimated total
        """
        try:
            thinking = await self._get_thinking(thinking_path, context)
            
            if not thinking:
                return {
                    "success": False,
                    "error": f"Sequential thinking process not found at path: {thinking_path}"
                }
            
            # Validate thought data
            if is_revision and revises_thought is None:
                return {
                    "success": False,
                    "error": "revises_thought must be provided when is_revision is true"
                }
            
            if branch_from_thought is not None and branch_id is None:
                return {
                    "success": False,
                    "error": "branch_id must be provided when branch_from_thought is specified"
                }
            
            # Create new thought
            new_thought = ThoughtModel(
                thought=thought,
                thought_number=thought_number,
                total_thoughts=total_thoughts,
                next_thought_needed=next_thought_needed,
                is_revision=is_revision,
                revises_thought=revises_thought,
                branch_from_thought=branch_from_thought,
                branch_id=branch_id,
                needs_more_thoughts=needs_more_thoughts
            )
            
            # Handle branch creation if needed
            if branch_from_thought is not None and branch_id is not None:
                # Create branch if it doesn't exist
                if branch_id not in thinking.branches:
                    # Find the parent thought ID
                    parent_thought_id = None
                    for tid, t in thinking.thoughts.items():
                        if t.thought_number == branch_from_thought:
                            parent_thought_id = tid
                            break
                    
                    if parent_thought_id is None:
                        return {
                            "success": False,
                            "error": f"Parent thought number {branch_from_thought} not found"
                        }
                    
                    # Create the branch
                    branch_name = f"Branch from thought {branch_from_thought}"
                    new_branch = ThoughtBranchModel(
                        id=branch_id,
                        name=branch_name,
                        description=f"Alternative thinking path branching from thought {branch_from_thought}",
                        parent_thought_id=parent_thought_id
                    )
                    thinking.branches[branch_id] = new_branch
                
                # Add the thought to the branch
                thinking.branches[branch_id].thought_ids.append(new_thought.id)
            
            # Add thought to thinking process
            thinking.thoughts[new_thought.id] = new_thought
            thinking.thought_history.append(new_thought.id)
            
            await self._save_thinking(thinking_path, thinking, context)
            
            # Format the thought for display
            formatted_thought = self._format_thought(new_thought)
            
            return {
                "success": True,
                "thought": new_thought.model_dump(),
                "formatted_thought": formatted_thought,
                "thinking": {
                    "thought_count": len(thinking.thought_history),
                    "branches": list(thinking.branches.keys()),
                    "next_thought_needed": new_thought.next_thought_needed
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @agentc_tool()
    async def get_thought(
        self,
        context: AbstractInteractionContext,
        thinking_path: str,
        thought_number: int,
        branch_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get a specific thought by its number.
        
        Args:
            thinking_path: Path to the thinking process in the format //workspace/thinking_id
            thought_number: The number of the thought to retrieve
            branch_id: The ID of the branch (if retrieving a thought from a branch)
        """
        try:
            thinking = await self._get_thinking(thinking_path, context)
            
            if not thinking:
                return {
                    "success": False,
                    "error": f"Sequential thinking process not found at path: {thinking_path}"
                }
            
            # Get thoughts to search in (either main sequence or branch)
            thought_ids = []
            if branch_id:
                if branch_id not in thinking.branches:
                    return {
                        "success": False,
                        "error": f"Branch with ID '{branch_id}' not found"
                    }
                thought_ids = thinking.branches[branch_id].thought_ids
            else:
                thought_ids = thinking.thought_history
            
            # Find the thought with the matching number
            for thought_id in thought_ids:
                thought = thinking.thoughts.get(thought_id)
                if thought and thought.thought_number == thought_number:
                    return {
                        "success": True,
                        "thought": thought.model_dump(),
                        "formatted_thought": self._format_thought(thought)
                    }
            
            return {
                "success": False,
                "error": f"Thought number {thought_number} not found"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @agentc_tool()
    async def list_thoughts(
        self,
        context: AbstractInteractionContext,
        thinking_path: str,
        branch_id: Optional[str] = None,
        include_content: bool = False
    ) -> Dict[str, Any]:
        """
        List all thoughts in a sequential thinking process.
        
        Args:
            thinking_path: Path to the thinking process in the format //workspace/thinking_id
            branch_id: The ID of the branch to list thoughts from (if listing a branch)
            include_content: Whether to include the full thought content
        """
        try:
            thinking = await self._get_thinking(thinking_path, context)
            
            if not thinking:
                return {
                    "success": False,
                    "error": f"Sequential thinking process not found at path: {thinking_path}"
                }
            
            # Get thoughts to list (either main sequence or branch)
            thought_ids = []
            if branch_id:
                if branch_id not in thinking.branches:
                    return {
                        "success": False,
                        "error": f"Branch with ID '{branch_id}' not found"
                    }
                thought_ids = thinking.branches[branch_id].thought_ids
            else:
                thought_ids = thinking.thought_history
            
            # Build the list of thoughts
            thoughts_list = []
            for thought_id in thought_ids:
                thought = thinking.thoughts.get(thought_id)
                if thought:
                    thought_data = {
                        "id": thought.id,
                        "thought_number": thought.thought_number,
                        "total_thoughts": thought.total_thoughts,
                        "next_thought_needed": thought.next_thought_needed,
                        "is_revision": thought.is_revision,
                        "revises_thought": thought.revises_thought,
                        "branch_from_thought": thought.branch_from_thought,
                        "branch_id": thought.branch_id,
                        "created_at": thought.created_at
                    }
                    if include_content:
                        thought_data["thought"] = thought.thought
                        thought_data["formatted_thought"] = self._format_thought(thought)
                    thoughts_list.append(thought_data)
            
            return {
                "success": True,
                "thoughts": thoughts_list,
                "branch_id": branch_id
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @agentc_tool()
    async def list_branches(
        self,
        context: AbstractInteractionContext,
        thinking_path: str
    ) -> Dict[str, Any]:
        """
        List all branches in a sequential thinking process.
        
        Args:
            thinking_path: Path to the thinking process in the format //workspace/thinking_id
        """
        try:
            thinking = await self._get_thinking(thinking_path, context)
            
            if not thinking:
                return {
                    "success": False,
                    "error": f"Sequential thinking process not found at path: {thinking_path}"
                }
            
            branches_list = []
            for branch_id, branch in thinking.branches.items():
                branches_list.append({
                    "id": branch.id,
                    "name": branch.name,
                    "description": branch.description,
                    "parent_thought_id": branch.parent_thought_id,
                    "thought_count": len(branch.thought_ids),
                    "created_at": branch.created_at
                })
            
            return {
                "success": True,
                "branches": branches_list
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @agentc_tool()
    async def create_branch(
        self,
        context: AbstractInteractionContext,
        thinking_path: str,
        parent_thought_number: int,
        name: str,
        description: str = ""
    ) -> Dict[str, Any]:
        """
        Create a new branch in a sequential thinking process.
        
        Args:
            thinking_path: Path to the thinking process in the format //workspace/thinking_id
            parent_thought_number: The thought number to branch from
            name: Name of the branch
            description: Description of the branch
        """
        try:
            thinking = await self._get_thinking(thinking_path, context)
            
            if not thinking:
                return {
                    "success": False,
                    "error": f"Sequential thinking process not found at path: {thinking_path}"
                }
            
            # Find the parent thought
            parent_thought_id = None
            for tid, thought in thinking.thoughts.items():
                if thought.thought_number == parent_thought_number:
                    parent_thought_id = tid
                    break
            
            if parent_thought_id is None:
                return {
                    "success": False,
                    "error": f"Parent thought number {parent_thought_number} not found"
                }
            
            # Create the branch
            new_branch = ThoughtBranchModel(
                name=name,
                description=description,
                parent_thought_id=parent_thought_id
            )
            
            thinking.branches[new_branch.id] = new_branch
            await self._save_thinking(thinking_path, thinking, context)
            
            return {
                "success": True,
                "branch": new_branch.model_dump()
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    @agentc_tool()
    async def delete_thinking(
        self,
        context: AbstractInteractionContext,
        thinking_path: str
    ) -> Dict[str, Any]:
        """
        Delete a sequential thinking process.
        
        Args:
            thinking_path: Path to the thinking process in the format //workspace/thinking_id
        """
        try:
            workspace_name, thinking_id = self._parse_thinking_path(thinking_path)
            thinking_meta = await self._get_thinking_meta(workspace_name, context)
            
            if thinking_id not in thinking_meta:
                return {
                    "success": False,
                    "error": f"Sequential thinking process not found at path: {thinking_path}"
                }
            
            # Remove the thinking process
            del thinking_meta[thinking_id]
            await self._save_thinking_meta(workspace_name, thinking_meta, context)
            
            return {
                "success": True,
                "message": f"Sequential thinking process at {thinking_path} has been deleted"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
