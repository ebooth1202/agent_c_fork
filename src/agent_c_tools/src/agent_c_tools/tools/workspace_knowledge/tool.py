from typing import TYPE_CHECKING, Any, Dict, List, Optional
from datetime import datetime

from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c_tools.tools.workspace_knowledge.models import KnowledgeGraph, Entity, Relation

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c_tools.tools.workspace.tool import WorkspaceTools


class WorkspaceKnowledgeTools(Toolset):
    """
    WorkspaceKnowledgeTools provides methods for creating and managing knowledge graphs using the metadata of a workspace.
    """
    name = 'wkg'

    def _parse_kg_path(self, kg_path: str) -> tuple[str, str]:
        """Parse a knowledge graph path into workspace name and knowledge graph ID."""
        if not kg_path.startswith("//"):
            raise ValueError(f"Invalid knowledge graph path format: {kg_path}. Must start with //")
        
        parts = kg_path.split("/")
        if len(parts) < 3:
            raise ValueError(f"Invalid knowledge graph path format: {kg_path}. Format should be //workspace/knowledge_graph_id")
        
        workspace_name = parts[2]
        kg_id = "/".join(parts[3:]) if len(parts) > 3 else "default"
        
        return workspace_name, kg_id
    
    async def _get_kg_meta(self, workspace_tool: 'WorkspaceTools', workspace_name: str) -> Dict[str, Any]:
        """Get the knowledge graphs metadata dictionary for a workspace."""
        error, workspace, key = workspace_tool.validate_and_get_workspace_path(f"//{workspace_name}/_kg")
        if error is not None:
            raise ValueError(f"Invalid workspace path: {workspace_name}. Error: {error}")
        
        kg_meta = await workspace.safe_metadata("_kg")
        return kg_meta or {}
    
    async def _save_kg_meta(self, workspace_tool: 'WorkspaceTools', workspace_name: str, kg_meta: Dict[str, Any]) -> Any:
        """Save the knowledge graphs metadata dictionary for a workspace."""
        error, workspace, key = workspace_tool.validate_and_get_workspace_path(f"//{workspace_name}/_kg")
        if error is not None:
            raise ValueError(f"Invalid workspace path: {workspace_name}. Error: {error}")

        val = await workspace.safe_metadata_write("_kg", kg_meta)
        await workspace.save_metadata()
        return val

    async def _get_kg(self, workspace_tool: 'WorkspaceTools', kg_path: str) -> Optional[KnowledgeGraph]:
        """Get a knowledge graph by its path."""
        workspace_name, kg_id = self._parse_kg_path(kg_path)
        kg_meta = await self._get_kg_meta(workspace_tool, workspace_name)
        
        if kg_id not in kg_meta:
            return None
        
        # Convert the JSON dict back to a KnowledgeGraph
        try:
            return KnowledgeGraph.model_validate(kg_meta[kg_id])
        except Exception as e:
            self._log.error(f"Error deserializing knowledge graph: {e}")
            return None
    
    async def _save_kg(self, workspace_tool: 'WorkspaceTools', kg_path: str, kg: KnowledgeGraph) -> None:
        """Save a knowledge graph to its path."""
        workspace_name, kg_id = self._parse_kg_path(kg_path)
        kg_meta = await self._get_kg_meta(workspace_tool, workspace_name)
        
        # Update the knowledge graph's updated_at timestamp
        kg.updated_at = datetime.now()
        
        # Convert the KnowledgeGraph to a dict for storage
        kg_meta[kg_id] = kg.model_dump()
        await self._save_kg_meta(workspace_tool, workspace_name, kg_meta)
    
    @agentc_tool()
    async def create_knowledge_graph(
        self, 
        context: 'InteractionContext',
        kg_path: str, 
        title: str, 
        description: str = ""
    ) -> KnowledgeGraph:
        """
        Create a new knowledge graph in a workspace.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
            title: Title of the knowledge graph
            description: Description of the knowledge graph
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return "WorkspaceTools not available"
        
        try:
            workspace_name, kg_id = self._parse_kg_path(kg_path)
            kg_meta = await self._get_kg_meta(workspace_tool, workspace_name)
            
            if kg_id in kg_meta:
                return f"Knowledge graph with ID '{kg_id}' already exists"
            
            new_kg = KnowledgeGraph(title=title, description=description)
            await self._save_kg(workspace_tool, kg_path, new_kg)
            
            return new_kg
        except Exception as e:
            self._log.error(f"Error creating knowledge graph: {e}")
            return f"Error creating knowledge graph: {str(e)}"
    
    @agentc_tool()
    async def list_knowledge_graphs(
        self, 
        context: 'InteractionContext',
        workspace: str
    ) -> Dict[str, List[Dict[str, Any]]]:
        """
        List all knowledge graphs in a workspace.
        
        Args:
            workspace: Name of the workspace
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return {"error": "WorkspaceTools not available"}
        
        try:
            kg_meta = await self._get_kg_meta(workspace_tool, workspace)
            
            kg_list = []
            for kg_id, kg_data in kg_meta.items():
                kg_list.append({
                    "id": kg_id,
                    "title": kg_data.get("title", ""),
                    "description": kg_data.get("description", ""),
                    "created_at": kg_data.get("created_at", ""),
                    "updated_at": kg_data.get("updated_at", "")
                })
            
            return {"knowledge_graphs": kg_list}
        except Exception as e:
            self._log.error(f"Error listing knowledge graphs: {e}")
            return {"error": f"Error listing knowledge graphs: {str(e)}"}
    
    @agentc_tool()
    async def get_knowledge_graph(
        self, 
        context: 'InteractionContext',
        kg_path: str
    ) -> KnowledgeGraph:
        """
        Get details of a knowledge graph.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return "WorkspaceTools not available"
        
        try:
            kg = await self._get_kg(workspace_tool, kg_path)
            
            if not kg:
                return f"Knowledge graph not found at path: {kg_path}"
            
            return kg
        except Exception as e:
            self._log.error(f"Error getting knowledge graph: {e}")
            return f"Error getting knowledge graph: {str(e)}"
    
    @agentc_tool()
    async def create_entities(
        self, 
        context: 'InteractionContext',
        kg_path: str, 
        entities: List[Dict[str, Any]]
    ) -> Dict[str, List[Dict[str, Any]]]:
        """
        Create new entities in the knowledge graph.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
            entities: List of entities to create, each with 'name', 'entity_type', and optional 'observations'
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return {"error": "WorkspaceTools not available"}
        
        try:
            kg = await self._get_kg(workspace_tool, kg_path)
            
            if not kg:
                return {"error": f"Knowledge graph not found at path: {kg_path}"}
            
            created_entities = []
            for entity_data in entities:
                name = entity_data.get("name")
                entity_type = entity_data.get("entity_type")
                observations = entity_data.get("observations", [])
                
                if not name or not entity_type:
                    continue
                
                if name in kg.entities:
                    continue  # Skip existing entities
                
                entity = Entity(
                    name=name,
                    entity_type=entity_type,
                    observations=observations
                )
                
                kg.entities[name] = entity
                created_entities.append(entity.model_dump())
            
            await self._save_kg(workspace_tool, kg_path, kg)
            
            return {"created_entities": created_entities}
        except Exception as e:
            self._log.error(f"Error creating entities: {e}")
            return {"error": f"Error creating entities: {str(e)}"}
    
    @agentc_tool()
    async def create_relations(
        self, 
        context: 'InteractionContext',
        kg_path: str, 
        relations: List[Dict[str, str]]
    ) -> Dict[str, Any]:
        """
        Create new relations between entities in the knowledge graph.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
            relations: List of relations to create, each with 'from_entity', 'to_entity', and 'relation_type'
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return {"error": "WorkspaceTools not available"}
        
        try:
            kg = await self._get_kg(workspace_tool, kg_path)
            
            if not kg:
                return {"error": f"Knowledge graph not found at path: {kg_path}"}
            
            created_relations = []
            for relation_data in relations:
                from_entity = relation_data.get("from_entity")
                to_entity = relation_data.get("to_entity")
                relation_type = relation_data.get("relation_type")
                
                if not from_entity or not to_entity or not relation_type:
                    continue
                
                # Verify that both entities exist
                if from_entity not in kg.entities:
                    return {"error": f"Source entity '{from_entity}' not found"}
                
                if to_entity not in kg.entities:
                    return {"error": f"Target entity '{to_entity}' not found"}
                
                # Check if the relation already exists
                if any(r.from_entity == from_entity and r.to_entity == to_entity and r.relation_type == relation_type 
                       for r in kg.relations):
                    continue  # Skip existing relations
                
                relation = Relation(
                    from_entity=from_entity,
                    to_entity=to_entity,
                    relation_type=relation_type
                )
                
                kg.relations.append(relation)
                created_relations.append(relation.model_dump())
            
            await self._save_kg(workspace_tool, kg_path, kg)
            
            return {"created_relations": created_relations}
        except Exception as e:
            self._log.error(f"Error creating relations: {e}")
            return {"error": f"Error creating relations: {str(e)}"}
    
    @agentc_tool()
    async def add_observations(
        self, 
        context: 'InteractionContext',
        kg_path: str, 
        observations: List[Dict[str, Any]]
    ) -> Dict[str, List[Dict[str, Any]]]:
        """
        Add observations to existing entities in the knowledge graph.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
            observations: List of observations to add, each with 'entity_name' and 'contents' (list of strings)
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return {"error": "WorkspaceTools not available"}
        
        try:
            kg = await self._get_kg(workspace_tool, kg_path)
            
            if not kg:
                return {"error": f"Knowledge graph not found at path: {kg_path}"}
            
            results = []
            for observation_data in observations:
                entity_name = observation_data.get("entity_name")
                contents = observation_data.get("contents", [])
                
                if not entity_name:
                    continue
                
                if entity_name not in kg.entities:
                    return {"error": f"Entity '{entity_name}' not found"}
                
                entity = kg.entities[entity_name]
                added_observations = []
                
                for content in contents:
                    if content not in entity.observations:
                        entity.observations.append(content)
                        added_observations.append(content)
                
                # Update the entity's updated_at timestamp
                entity.updated_at = datetime.now()
                
                results.append({
                    "entity_name": entity_name,
                    "added_observations": added_observations
                })
            
            await self._save_kg(workspace_tool, kg_path, kg)
            
            return {"results": results}
        except Exception as e:
            self._log.error(f"Error adding observations: {e}")
            return {"error": f"Error adding observations: {str(e)}"}
    
    @agentc_tool()
    async def delete_entities(
        self, 
        context: 'InteractionContext',
        kg_path: str, 
        entity_names: List[str]
    ) -> Dict[str, List[str]]:
        """
        Delete entities and their associated relations from the knowledge graph.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
            entity_names: List of entity names to delete
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return {"error": "WorkspaceTools not available"}
        
        try:
            kg = await self._get_kg(workspace_tool, kg_path)
            
            if not kg:
                return {"error": f"Knowledge graph not found at path: {kg_path}"}
            
            deleted_entities = []
            for entity_name in entity_names:
                if entity_name in kg.entities:
                    deleted_entities.append(entity_name)
                    del kg.entities[entity_name]
            
            # Delete any relations involving these entities
            kg.relations = [r for r in kg.relations 
                           if r.from_entity not in entity_names and r.to_entity not in entity_names]
            
            await self._save_kg(workspace_tool, kg_path, kg)
            
            return {"deleted_entities": deleted_entities}
        except Exception as e:
            self._log.error(f"Error deleting entities: {e}")
            return {"error": f"Error deleting entities: {str(e)}"}
    
    @agentc_tool()
    async def delete_observations(
        self, 
        context: 'InteractionContext',
        kg_path: str, 
        deletions: List[Dict[str, Any]]
    ) -> str:
        """
        Delete specific observations from entities in the knowledge graph.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
            deletions: List of observation deletions, each with 'entity_name' and 'observations' (list of strings)
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return "WorkspaceTools not available"
        
        try:
            kg = await self._get_kg(workspace_tool, kg_path)
            
            if not kg:
                return f"Knowledge graph not found at path: {kg_path}"
            
            for deletion in deletions:
                entity_name = deletion.get("entity_name")
                observations = deletion.get("observations", [])
                
                if not entity_name:
                    continue
                
                if entity_name not in kg.entities:
                    continue
                
                entity = kg.entities[entity_name]
                entity.observations = [o for o in entity.observations if o not in observations]
                
                # Update the entity's updated_at timestamp
                entity.updated_at = datetime.now()
            
            await self._save_kg(workspace_tool, kg_path, kg)
            
            return "Observations deleted successfully"
        except Exception as e:
            self._log.error(f"Error deleting observations: {e}")
            return f"Error deleting observations: {str(e)}"
    
    @agentc_tool()
    async def delete_relations(
        self, 
        context: 'InteractionContext',
        kg_path: str, 
        relations: List[Dict[str, str]]
    ) -> Dict[str, int]:
        """
        Delete specific relations from the knowledge graph.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
            relations: List of relations to delete, each with 'from_entity', 'to_entity', and 'relation_type'
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return {"error": "WorkspaceTools not available"}
        
        try:
            kg = await self._get_kg(workspace_tool, kg_path)
            
            if not kg:
                return {"error": f"Knowledge graph not found at path: {kg_path}"}
            
            initial_count = len(kg.relations)
            for relation_data in relations:
                from_entity = relation_data.get("from_entity")
                to_entity = relation_data.get("to_entity")
                relation_type = relation_data.get("relation_type")
                
                if not from_entity or not to_entity or not relation_type:
                    continue
                
                kg.relations = [r for r in kg.relations 
                              if not (r.from_entity == from_entity and 
                                     r.to_entity == to_entity and 
                                     r.relation_type == relation_type)]
            
            deleted_count = initial_count - len(kg.relations)
            await self._save_kg(workspace_tool, kg_path, kg)
            
            return {"deleted_count": deleted_count}
        except Exception as e:
            self._log.error(f"Error deleting relations: {e}")
            return {"error": f"Error deleting relations: {str(e)}"}
    
    @agentc_tool()
    async def search_nodes(
        self, 
        context: 'InteractionContext',
        kg_path: str, 
        query: str
    ) -> Dict[str, Any]:
        """
        Search for nodes in the knowledge graph based on a query.
        
        Searches entity names, types, and observation content for matches.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
            query: Search query to match against entity names, types, and observation content
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return {"error": "WorkspaceTools not available"}
        
        try:
            kg = await self._get_kg(workspace_tool, kg_path)
            
            if not kg:
                return {"error": f"Knowledge graph not found at path: {kg_path}"}
            
            # Filter entities
            matching_entities = {}
            for name, entity in kg.entities.items():
                if (query.lower() in name.lower() or 
                    query.lower() in entity.entity_type.lower() or 
                    any(query.lower() in obs.lower() for obs in entity.observations)):
                    matching_entities[name] = entity.model_dump()
            
            # Filter relations to only include those between matching entities
            matching_relations = []
            for relation in kg.relations:
                if relation.from_entity in matching_entities and relation.to_entity in matching_entities:
                    matching_relations.append(relation.model_dump())
            
            return {
                "entities": matching_entities,
                "relations": matching_relations
            }
        except Exception as e:
            self._log.error(f"Error searching nodes: {e}")
            return {"error": f"Error searching nodes: {str(e)}"}
    
    @agentc_tool()
    async def get_nodes(
        self, 
        context: 'InteractionContext',
        kg_path: str, 
        names: List[str]
    ) -> Dict[str, Any]:
        """
        Get specific nodes in the knowledge graph by their names.
        
        Args:
            kg_path: Path to the knowledge graph in the format //workspace/knowledge_graph_id
            names: List of entity names to retrieve
        """
        workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        if not workspace_tool:
            return {"error": "WorkspaceTools not available"}
        
        try:
            kg = await self._get_kg(workspace_tool, kg_path)
            
            if not kg:
                return {"error": f"Knowledge graph not found at path: {kg_path}"}
            
            # Filter entities
            matching_entities = {}
            for name in names:
                if name in kg.entities:
                    matching_entities[name] = kg.entities[name].model_dump()
            
            # Filter relations to only include those between matching entities
            matching_relations = []
            for relation in kg.relations:
                if relation.from_entity in matching_entities and relation.to_entity in matching_entities:
                    matching_relations.append(relation.model_dump())
            
            return {
                "entities": matching_entities,
                "relations": matching_relations
            }
        except Exception as e:
            self._log.error(f"Error getting nodes: {e}")
            return {"error": f"Error getting nodes: {str(e)}"}
