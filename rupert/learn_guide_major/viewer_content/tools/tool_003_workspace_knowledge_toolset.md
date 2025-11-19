# TOOL-018: WorkspaceKnowledgeTools

**Category**: Tools  
**Type**: Toolset

## Overview

Build and query structured knowledge graphs within workspaces to capture relationships, entities, and observations from codebase analysis, research, or any domain requiring relationship mapping.

## Quick Navigation

Jump to specific tools:
- [create_knowledge_graph](#create-knowledge-graph)
- [list_knowledge_graphs](#list-knowledge-graphs)
- [get_knowledge_graph](#get-knowledge-graph)
- [create_entities](#create-entities)
- [create_relations](#create-relations)
- [add_observations](#add-observations)
- [search_nodes](#search-nodes)
- [get_nodes](#get-nodes)
- [delete_entities](#delete-entities)
- [delete_relations](#delete-relations)
- [delete_observations](#delete-observations)

## What is a Knowledge Graph?

A knowledge graph represents information as a network of:
- **Entities**: Things (classes, modules, APIs, concepts)
- **Relations**: How entities connect (depends_on, implements, uses)
- **Observations**: Facts about entities (security_rating: high, complexity: medium)

## Why Use Knowledge Graphs?

### Traditional Approach
```
Agent analyzes codebase
Creates text document with findings
Information buried in paragraphs
Hard to query later
Relationships implicit
```

### Knowledge Graph Approach
```
Agent analyzes codebase
Creates entities (Classes, Modules)
Defines relations (depends_on, implements)
Adds observations (complexity, security)
Can query: "Show all high-complexity classes"
Can query: "What depends on Module X?"
Relationships explicit and queryable
```

## Core Concepts

### Entities
Things that exist in your domain:
```python
# Example: Code entities
- Class: "PremiumCalculator"
- Module: "billing_engine"
- API: "calculate_premium"

# Example: Research entities
- Tool: "WorkspaceTools"
- Technique: "Two-Pass Analysis"
- Concept: "Context Management"
```

### Relations
How entities connect:
```python
# Code relationships
"PremiumCalculator" --depends_on--> "RatingEngine"
"billing_engine" --contains--> "PremiumCalculator"

# Research relationships
"WorkspaceTools" --enables--> "File Analysis"
"Context Management" --requires--> "Progressive Summarization"
```

### Observations
Facts about entities:
```python
# Code observations
PremiumCalculator:
  - complexity: high
  - security_rating: critical
  - line_count: 450

# Research observations
WorkspaceTools:
  - category: file_operations
  - complexity: beginner
  - use_frequency: high
```

## When to Use This Suite

**✅ Good For:**
- Mapping codebase architecture and dependencies
- Capturing complex relationships during analysis
- Building queryable knowledge bases
- Research and discovery projects
- Understanding system interconnections

**❌ Not Ideal For:**
- Simple file storage (use **TOOL-001: WorkspaceTools**)
- Task tracking (use **TOOL-009: WorkspacePlanningTools**)
- Linear thinking processes (use **TOOL-030: WorkspaceSequentialThinkingTools**)
- Simple key-value storage (use **WorkspaceMetadataTools**)

## Available Functions

### Graph Management
| Function | Purpose |
|----------|---------|
| **create_knowledge_graph** | Create new knowledge graph |
| **list_knowledge_graphs** | List all graphs in workspace |
| **get_knowledge_graph** | View graph structure |

### Adding Knowledge
| Function | Purpose |
|----------|---------|
| **create_entities** | Add entities to graph |
| **create_relations** | Connect entities |
| **add_observations** | Add facts about entities |

### Querying Knowledge
| Function | Purpose |
|----------|---------|
| **search_nodes** | Find entities by criteria |
| **get_nodes** | Retrieve specific entities |

### Removing Knowledge
| Function | Purpose |
|----------|---------|
| **delete_entities** | Remove entities |
| **delete_relations** | Remove connections |
| **delete_observations** | Remove facts |

## Common Workflows

### Workflow 1: Codebase Analysis
```python
# 1. Create graph
create_knowledge_graph(
    workspace="project",
    graph_id="codebase_structure"
)

# 2. Add entities (classes, modules)
create_entities(
    workspace="project",
    graph_id="codebase_structure",
    entities=[
        {"name": "PremiumCalculator", "type": "class"},
        {"name": "RatingEngine", "type": "class"},
        {"name": "billing_engine", "type": "module"}
    ]
)

# 3. Define relations
create_relations(
    workspace="project",
    graph_id="codebase_structure",
    relations=[
        {
            "from": "PremiumCalculator",
            "to": "RatingEngine",
            "type": "depends_on"
        }
    ]
)

# 4. Add observations
add_observations(
    workspace="project",
    graph_id="codebase_structure",
    observations=[
        {
            "entity": "PremiumCalculator",
            "fact": "complexity",
            "value": "high"
        }
    ]
)

# 5. Query
high_complexity = search_nodes(
    workspace="project",
    graph_id="codebase_structure",
    criteria={"fact": "complexity", "value": "high"}
)
```

### Workflow 2: Dependency Analysis
```python
# Find what depends on a module
dependencies = search_nodes(
    graph_id="codebase",
    criteria={"relation_to": "ModuleX", "relation_type": "depends_on"}
)

# Find all dependants
dependants = search_nodes(
    graph_id="codebase",
    criteria={"relation_from": "ModuleX", "relation_type": "depends_on"}
)
```

### Workflow 3: Research Knowledge Base
```python
# Create research graph
create_knowledge_graph(graph_id="agent_c_tools")

# Add tool entities
create_entities(entities=[
    {"name": "WorkspaceTools", "type": "tool_suite"},
    {"name": "workspace_tree", "type": "function"}
])

# Relate functions to suites
create_relations(relations=[
    {
        "from": "workspace_tree",
        "to": "WorkspaceTools",
        "type": "part_of"
    }
])

# Add metadata
add_observations(observations=[
    {
        "entity": "workspace_tree",
        "fact": "complexity",
        "value": "beginner"
    }
])
```

## Knowledge Graphs vs Other Tools

| Need | Use This | Not This |
|------|----------|----------|
| **Map dependencies** | Knowledge Graph | Text document |
| **Query relationships** | Knowledge Graph | Planning Tool |
| **Store structured facts** | Knowledge Graph | Metadata Tool |
| **Track tasks** | Planning Tool | Knowledge Graph |
| **Store simple data** | Metadata Tool | Knowledge Graph |

## Data Structure

### Entities
```json
{
  "name": "EntityName",
  "type": "entity_type",
  "created_at": "timestamp"
}
```

### Relations
```json
{
  "from": "EntityA",
  "to": "EntityB",
  "type": "relation_type",
  "created_at": "timestamp"
}
```

### Observations
```json
{
  "entity": "EntityName",
  "fact": "property_name",
  "value": "property_value",
  "created_at": "timestamp"
}
```

## Storage

- Graphs stored in workspace metadata under `_knowledge_graphs` key
- Each graph is a separate namespace
- Persists across sessions automatically
- Queryable using search_nodes and get_nodes

## Real-World Example

```python
# Analyzing a billing system

# Entities found
- PremiumCalculator (class)
- RatingEngine (class)
- PolicyValidator (class)
- billing_engine (module)

# Relations discovered
PremiumCalculator --depends_on--> RatingEngine
PremiumCalculator --depends_on--> PolicyValidator
billing_engine --contains--> PremiumCalculator
billing_engine --contains--> RatingEngine

# Observations captured
PremiumCalculator:
  - complexity: high
  - security_rating: critical
  - test_coverage: 85%

RatingEngine:
  - complexity: medium
  - security_rating: high
  - line_count: 320

# Queries enabled
- "What does PremiumCalculator depend on?"
  Answer: RatingEngine, PolicyValidator

- "What are the high-complexity classes?"
  Answer: PremiumCalculator

- "What's in the billing_engine module?"
  Answer: PremiumCalculator, RatingEngine
```

## Best Practices

1. **Clear Entity Names**: Use descriptive, unique names
2. **Consistent Types**: Establish type conventions (class, module, function)
3. **Meaningful Relations**: Use clear relation types (depends_on, implements, contains)
4. **Structured Observations**: Use consistent fact names across entities
5. **Query-Oriented Design**: Structure data to support expected queries

## Related Tools

- **WorkspaceTools** - Reading code to populate graphs
- **AceProtoTools** - Analyzing code for entity discovery
- **WorkspacePlanningTools** - Tracking analysis work

## Related Techniques

- **TECH-003: Progressive Discovery** - Incremental graph building
- **TECH-007: Dependency Mapping** - Using graphs for dependencies

---

## create_knowledge_graph {#create-knowledge-graph}

**Tool Type**: Knowledge Graph Function

## Function Name

`create_knowledge_graph`

## Purpose

Creates a new empty knowledge graph in the workspace as a container for entities, relations, and observations.

## Usage

```python
create_knowledge_graph(
    workspace="project",
    graph_id="codebase_analysis",
    description="Architecture and dependencies of the billing system"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Unique identifier for this graph |
| description | string | No | None | Human-readable description |

## Output

Returns graph metadata:
- graph_id
- workspace
- description
- creation timestamp
- empty entity/relation counts

## When to Use

**✅ Use This Function When:**
- Starting a new analysis project
- Need to map relationships in a domain
- Building knowledge base for research
- Analyzing codebase architecture

**❌ Don't Use This Function When:**
- Just need simple key-value storage (use **WorkspaceMetadataTools**)
- Tracking tasks (use **WorkspacePlanningTools**)
- No relationships to map

## Graph Naming Conventions

**Good Names:**
- `codebase_structure`
- `api_dependencies`
- `billing_system_analysis`
- `tool_capabilities_map`

**Bad Names:**
- `graph1` (not descriptive)
- `temp` (unclear purpose)
- `stuff` (vague)

## Examples

### Example 1: Code Analysis
```python
create_knowledge_graph(
    workspace="project",
    graph_id="codebase_architecture",
    description="Class structure and dependencies"
)
```

### Example 2: Research Project
```python
create_knowledge_graph(
    workspace="research",
    graph_id="agent_c_capabilities",
    description="Mapping of tools, techniques, and use cases"
)
```

### Example 3: Dependency Analysis
```python
create_knowledge_graph(
    workspace="project",
    graph_id="module_dependencies",
    description="Inter-module dependency graph for refactoring analysis"
)
```

## After Creating Graph

```
Step 1: create_knowledge_graph
         ↓
Step 2: create_entities (add things)
         ↓
Step 3: create_relations (connect them)
         ↓
Step 4: add_observations (add facts)
         ↓
Step 5: search_nodes (query)
```

## Storage Location

Graphs stored in workspace metadata:
```
//workspace/meta/_knowledge_graphs/graph_id
```

## Best Practices

- Use descriptive graph_id that indicates purpose
- Add helpful description for context
- One graph per distinct domain or analysis
- Plan entity types and relation types before adding data

## Related Functions

- **create_entities** - Add entities to graph
- **list_knowledge_graphs** - View all graphs
- **get_knowledge_graph** - View graph structure

---

## list_knowledge_graphs {#list-knowledge-graphs}

**Tool Type**: Knowledge Graph Function

## Function Name

`list_knowledge_graphs`

## Purpose

Lists all knowledge graphs in a workspace with their metadata and summary statistics.

## Usage

```python
list_knowledge_graphs(
    workspace="project"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |

## Output

Returns list of graph objects, each containing:
- graph_id
- description
- entity_count
- relation_count
- observation_count
- creation timestamp

## When to Use

**✅ Use This Function When:**
- Checking what graphs exist in workspace
- Getting overview of available knowledge bases
- Finding graph_id for subsequent operations
- Reviewing graph statistics

**❌ Don't Use This Function When:**
- Need details of specific graph (use **get_knowledge_graph**)
- Need to query entities (use **search_nodes**)

## Example

```python
graphs = list_knowledge_graphs(workspace="project")

# Output:
[
    {
        "graph_id": "codebase_structure",
        "description": "Architecture analysis",
        "entity_count": 45,
        "relation_count": 67,
        "observation_count": 120,
        "created_at": "2024-01-15T10:30:00Z"
    },
    {
        "graph_id": "api_dependencies",
        "description": "API endpoint relationships",
        "entity_count": 23,
        "relation_count": 34,
        "observation_count": 56,
        "created_at": "2024-01-14T09:15:00Z"
    }
]
```

## Common Workflow

```python
# 1. List available graphs
graphs = list_knowledge_graphs("project")

# 2. Find graph of interest
target = [g for g in graphs if "codebase" in g['graph_id']][0]

# 3. Get details
details = get_knowledge_graph(
    workspace="project",
    graph_id=target['graph_id']
)

# 4. Query entities
results = search_nodes(
    workspace="project",
    graph_id=target['graph_id'],
    criteria={"type": "class"}
)
```

## Related Functions

- **create_knowledge_graph** - Create new graphs
- **get_knowledge_graph** - Get graph details

---

## get_knowledge_graph {#get-knowledge-graph}

**Tool Type**: Knowledge Graph Function

## Function Name

`get_knowledge_graph`

## Purpose

Retrieves complete details of a specific knowledge graph including all entities, relations, and observations.

## Usage

```python
get_knowledge_graph(
    workspace="project",
    graph_id="codebase_structure"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Graph identifier |

## Output

Returns complete graph structure:
```json
{
  "graph_id": "codebase_structure",
  "description": "...",
  "entities": [
    {"name": "EntityA", "type": "class"},
    {"name": "EntityB", "type": "module"}
  ],
  "relations": [
    {"from": "EntityA", "to": "EntityB", "type": "depends_on"}
  ],
  "observations": [
    {"entity": "EntityA", "fact": "complexity", "value": "high"}
  ],
  "created_at": "..."
}
```

## When to Use

**✅ Use This Function When:**
- Need complete graph overview
- Reviewing graph structure
- Exporting graph data
- Debugging graph content

**❌ Don't Use This Function When:**
- Graph is very large (use search_nodes for targeted queries)
- Only need specific entities (use **get_nodes**)
- Looking for specific relationships (use **search_nodes**)

## Performance Consideration

**⚠️ WARNING**: Returns complete graph. For large graphs (100+ entities), consider using search_nodes for targeted queries instead.

## Examples

### Example 1: Review Graph
```python
graph = get_knowledge_graph(
    workspace="project",
    graph_id="codebase_structure"
)

print(f"Entities: {len(graph['entities'])}")
print(f"Relations: {len(graph['relations'])}")
print(f"Observations: {len(graph['observations'])}")
```

### Example 2: Export for Visualization
```python
graph = get_knowledge_graph(
    workspace="project",
    graph_id="dependencies"
)

# Convert to visualization format
# Generate diagram from relations
```

## Related Functions

- **list_knowledge_graphs** - Find graph_id first
- **search_nodes** - Targeted queries for large graphs
- **get_nodes** - Get specific entities

---

## create_entities {#create-entities}

**Tool Type**: Knowledge Graph Function

## Function Name

`create_entities`

## Purpose

Adds entities (nodes) to a knowledge graph representing things in your domain (classes, modules, concepts, etc.).

## Usage

```python
create_entities(
    workspace="project",
    graph_id="codebase_structure",
    entities=[
        {"name": "PremiumCalculator", "type": "class"},
        {"name": "RatingEngine", "type": "class"},
        {"name": "billing_engine", "type": "module"}
    ]
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Graph identifier |
| entities | list | Yes | N/A | List of entity objects |

### Entity Object Structure

```json
{
  "name": "EntityName",      // Required: Unique identifier
  "type": "entity_type"      // Optional: Category/classification
}
```

## Output

Returns list of created entity objects with timestamps.

## Entity Naming Guidelines

### ✅ Good Entity Names

**Unique and Descriptive:**
```python
entities=[
    {"name": "PremiumCalculator", "type": "class"},
    {"name": "billing.PremiumCalculator", "type": "class"},  # With namespace
    {"name": "calculate_premium", "type": "function"},
    {"name": "billing_engine", "type": "module"}
]
```

### ❌ Poor Entity Names

**Too Generic:**
```python
entities=[
    {"name": "class1", "type": "class"},      # Not descriptive
    {"name": "thing", "type": "unknown"},     # Vague
    {"name": "temp", "type": "module"}        # Unclear
]
```

## Entity Types

Define consistent types for your domain:

### Code Analysis Types
```python
- "class"
- "module"
- "function"
- "interface"
- "package"
```

### Research Types
```python
- "tool_suite"
- "function"
- "technique"
- "concept"
- "use_case"
```

### System Architecture Types
```python
- "service"
- "database"
- "api"
- "queue"
- "cache"
```

## When to Use

**✅ Use This Function When:**
- Discovered new components in analysis
- Building initial graph structure
- Adding batch of related entities
- Populating graph from code analysis

**❌ Don't Use This Function When:**
- Entities already exist (duplicates will be rejected)
- Need to add relationships (use **create_relations**)
- Need to add facts (use **add_observations**)

## Examples

### Example 1: Code Entities
```python
create_entities(
    workspace="project",
    graph_id="codebase",
    entities=[
        {"name": "AuthController", "type": "class"},
        {"name": "UserService", "type": "class"},
        {"name": "auth_module", "type": "module"},
        {"name": "authenticate", "type": "function"}
    ]
)
```

### Example 2: System Components
```python
create_entities(
    workspace="architecture",
    graph_id="system_map",
    entities=[
        {"name": "APIGateway", "type": "service"},
        {"name": "UserDatabase", "type": "database"},
        {"name": "CacheLayer", "type": "cache"},
        {"name": "MessageQueue", "type": "queue"}
    ]
)
```

### Example 3: Research Concepts
```python
create_entities(
    workspace="research",
    graph_id="tool_capabilities",
    entities=[
        {"name": "WorkspaceTools", "type": "tool_suite"},
        {"name": "workspace_tree", "type": "function"},
        {"name": "Context Management", "type": "concept"}
    ]
)
```

## Batch Creation

Add multiple related entities at once:

```python
# Discovered all classes in a module
classes = []
for class_name in discovered_classes:
    classes.append({
        "name": class_name,
        "type": "class"
    })

create_entities(
    workspace="project",
    graph_id="codebase",
    entities=classes
)
```

## After Creating Entities

```
Step 1: create_entities (add things)
         ↓
Step 2: create_relations (connect them)
         ↓
Step 3: add_observations (add facts)
```

## Handling Duplicates

```python
# Entities are unique by name
# Attempting to create duplicate will be rejected

create_entities(entities=[
    {"name": "Calculator", "type": "class"}
])

# Later...
create_entities(entities=[
    {"name": "Calculator", "type": "class"}  # Will fail
])
```

## Best Practices

1. **Consistent Naming**: Use clear conventions (CamelCase, snake_case)
2. **Type Consistency**: Define type taxonomy upfront
3. **Unique Names**: Ensure names are unique within graph
4. **Batch Operations**: Add related entities together
5. **Descriptive Names**: Names should convey meaning

## Common Workflow

```python
# 1. Create graph
create_knowledge_graph(graph_id="analysis")

# 2. Add entities discovered
create_entities(entities=[...])

# 3. Define relationships
create_relations(relations=[...])

# 4. Add observations
add_observations(observations=[...])
```

## Related Functions

- **create_relations** - Connect entities
- **add_observations** - Add facts about entities
- **delete_entities** - Remove entities
- **get_nodes** - Retrieve entities

---

## create_relations {#create-relations}

**Tool Type**: Knowledge Graph Function

## Function Name

`create_relations`

## Purpose

Creates directed relationships between entities in a knowledge graph, defining how things connect.

## Usage

```python
create_relations(
    workspace="project",
    graph_id="codebase_structure",
    relations=[
        {
            "from": "PremiumCalculator",
            "to": "RatingEngine",
            "type": "depends_on"
        },
        {
            "from": "billing_engine",
            "to": "PremiumCalculator",
            "type": "contains"
        }
    ]
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Graph identifier |
| relations | list | Yes | N/A | List of relation objects |

### Relation Object Structure

```json
{
  "from": "EntityA",          // Required: Source entity name
  "to": "EntityB",            // Required: Target entity name
  "type": "relation_type"     // Required: Relationship type
}
```

## Relations Are Directional

```python
# A depends_on B (A needs B)
{"from": "A", "to": "B", "type": "depends_on"}

# B depends_on A (B needs A) - DIFFERENT meaning
{"from": "B", "to": "A", "type": "depends_on"}
```

## Relation Type Guidelines

### Code Analysis Relations

```python
"depends_on"    # Class A needs Class B
"implements"    # Class A implements Interface B
"extends"       # Class A extends Class B
"contains"      # Module A contains Class B
"calls"         # Function A calls Function B
"imports"       # Module A imports Module B
```

### System Architecture Relations

```python
"connects_to"   # Service A connects to Service B
"stores_in"     # Service A stores data in Database B
"publishes_to"  # Service A publishes to Queue B
"consumes_from" # Service A consumes from Queue B
```

### Research Relations

```python
"part_of"       # Function A is part of Suite B
"enables"       # Tool A enables Technique B
"requires"      # Technique A requires Tool B
"related_to"    # Concept A relates to Concept B
```

## When to Use

**✅ Use This Function When:**
- Mapping dependencies between components
- Capturing hierarchical relationships
- Documenting interactions
- Building relationship network

**❌ Don't Use This Function When:**
- Entities don't exist yet (create entities first with **create_entities**)
- Adding properties to entities (use **add_observations**)

## Examples

### Example 1: Dependency Mapping
```python
create_relations(
    workspace="project",
    graph_id="codebase",
    relations=[
        {"from": "PaymentService", "to": "DatabaseClient", "type": "depends_on"},
        {"from": "PaymentService", "to": "LoggingService", "type": "depends_on"},
        {"from": "PaymentService", "to": "ValidationService", "type": "depends_on"}
    ]
)
```

### Example 2: Module Hierarchy
```python
create_relations(
    workspace="project",
    graph_id="structure",
    relations=[
        {"from": "auth_module", "to": "AuthController", "type": "contains"},
        {"from": "auth_module", "to": "AuthService", "type": "contains"},
        {"from": "auth_module", "to": "TokenValidator", "type": "contains"}
    ]
)
```

### Example 3: Call Graph
```python
create_relations(
    workspace="project",
    graph_id="execution_flow",
    relations=[
        {"from": "main", "to": "initialize", "type": "calls"},
        {"from": "initialize", "to": "setup_database", "type": "calls"},
        {"from": "initialize", "to": "load_config", "type": "calls"}
    ]
)
```

### Example 4: Research Structure
```python
create_relations(
    workspace="research",
    graph_id="tool_map",
    relations=[
        {"from": "workspace_tree", "to": "WorkspaceTools", "type": "part_of"},
        {"from": "WorkspaceTools", "to": "File Analysis", "type": "enables"},
        {"from": "Context Management", "to": "WorkspaceTools", "type": "requires"}
    ]
)
```

## Querying Relations

After creating relations, query them:

```python
# Find what PremiumCalculator depends on
dependencies = search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"from": "PremiumCalculator", "relation_type": "depends_on"}
)

# Find what depends on RatingEngine
dependents = search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"to": "RatingEngine", "relation_type": "depends_on"}
)
```

## Multiple Relations Between Same Entities

You can have multiple relation types between same entities:

```python
create_relations(relations=[
    {"from": "A", "to": "B", "type": "depends_on"},
    {"from": "A", "to": "B", "type": "calls"}
])
# Both valid - different relationship types
```

## Best Practices

1. **Consistent Types**: Define relation type vocabulary upfront
2. **Clear Direction**: Ensure "from" and "to" are semantically correct
3. **Meaningful Types**: Use relation types that convey clear meaning
4. **Batch Creation**: Add related relationships together
5. **Bidirectional Capture**: If relationship goes both ways, add both

### Example of Bidirectional
```python
# A and B interact with each other
create_relations(relations=[
    {"from": "ServiceA", "to": "ServiceB", "type": "calls"},
    {"from": "ServiceB", "to": "ServiceA", "type": "calls"}
])
```

## Common Workflow

```python
# 1. Create entities
create_entities(entities=[
    {"name": "A", "type": "class"},
    {"name": "B", "type": "class"},
    {"name": "C", "type": "class"}
])

# 2. Create relations
create_relations(relations=[
    {"from": "A", "to": "B", "type": "depends_on"},
    {"from": "B", "to": "C", "type": "depends_on"}
])

# 3. Query relationship chains
# "What does A depend on transitively?"
# Answer: B (direct), C (indirect through B)
```

## Visualization Ready

Relations enable graph visualization:

```
PremiumCalculator --depends_on--> RatingEngine
       |
       +--depends_on--> PolicyValidator
       |
       +--contains--> calculate_premium
```

## Related Functions

- **create_entities** - Create entities to relate
- **search_nodes** - Query by relationships
- **delete_relations** - Remove relationships

---

## add_observations {#add-observations}

**Tool Type**: Knowledge Graph Function

## Function Name

`add_observations`

## Purpose

Adds facts and properties to entities in a knowledge graph, capturing descriptive information.

## Usage

```python
add_observations(
    workspace="project",
    graph_id="codebase_structure",
    observations=[
        {
            "entity": "PremiumCalculator",
            "fact": "complexity",
            "value": "high"
        },
        {
            "entity": "PremiumCalculator",
            "fact": "security_rating",
            "value": "critical"
        },
        {
            "entity": "PremiumCalculator",
            "fact": "line_count",
            "value": "450"
        }
    ]
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Graph identifier |
| observations | list | Yes | N/A | List of observation objects |

### Observation Object Structure

```json
{
  "entity": "EntityName",     // Required: Entity to describe
  "fact": "property_name",    // Required: Property/attribute name
  "value": "property_value"   // Required: Value (string/number/boolean)
}
```

## Observation Types

### Code Analysis Observations

```python
observations=[
    {"entity": "ClassName", "fact": "complexity", "value": "high"},
    {"entity": "ClassName", "fact": "line_count", "value": "450"},
    {"entity": "ClassName", "fact": "test_coverage", "value": "85"},
    {"entity": "ClassName", "fact": "security_rating", "value": "critical"},
    {"entity": "ClassName", "fact": "maintainability", "value": "low"},
    {"entity": "ClassName", "fact": "cyclomatic_complexity", "value": "15"}
]
```

### System Observations

```python
observations=[
    {"entity": "ServiceA", "fact": "status", "value": "active"},
    {"entity": "ServiceA", "fact": "instance_count", "value": "3"},
    {"entity": "ServiceA", "fact": "memory_usage", "value": "2.5GB"},
    {"entity": "DatabaseB", "fact": "size", "value": "50GB"},
    {"entity": "DatabaseB", "fact": "backup_status", "value": "current"}
]
```

### Research Observations

```python
observations=[
    {"entity": "workspace_tree", "fact": "difficulty", "value": "beginner"},
    {"entity": "workspace_tree", "fact": "use_frequency", "value": "high"},
    {"entity": "workspace_tree", "fact": "category", "value": "reconnaissance"}
]
```

## When to Use

**✅ Use This Function When:**
- Adding properties to entities
- Capturing analysis findings
- Recording metrics or measurements
- Documenting entity characteristics

**❌ Don't Use This Function When:**
- Creating relationships (use **create_relations**)
- Entity doesn't exist (create with **create_entities** first)

## Multiple Observations per Entity

Entities can have many observations:

```python
add_observations(observations=[
    {"entity": "Calculator", "fact": "complexity", "value": "high"},
    {"entity": "Calculator", "fact": "author", "value": "TeamA"},
    {"entity": "Calculator", "fact": "last_modified", "value": "2024-01-15"},
    {"entity": "Calculator", "fact": "critical", "value": "true"}
])
```

## Querying by Observations

After adding observations, query by them:

```python
# Find all high-complexity entities
high_complexity = search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"fact": "complexity", "value": "high"}
)

# Find all critical security entities
critical = search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"fact": "security_rating", "value": "critical"}
)
```

## Structured vs Unstructured Facts

### ✅ Structured Facts (Better)

Use consistent fact names across entities:

```python
observations=[
    {"entity": "ClassA", "fact": "complexity", "value": "high"},
    {"entity": "ClassB", "fact": "complexity", "value": "low"},
    {"entity": "ClassC", "fact": "complexity", "value": "medium"}
]
# Enables: "Show all high-complexity classes"
```

### ❌ Unstructured Facts (Harder to Query)

```python
observations=[
    {"entity": "ClassA", "fact": "complexity_level", "value": "high"},
    {"entity": "ClassB", "fact": "complex", "value": "no"},
    {"entity": "ClassC", "fact": "how_complex", "value": "sort of"}
]
# Harder to query consistently
```

## Fact Naming Conventions

**Good Fact Names:**
- `complexity` (not `complex` or `is_complex`)
- `line_count` (not `lines` or `loc`)
- `security_rating` (not `security` or `secure`)
- `test_coverage` (not `tests` or `coverage`)

**Consistency is Key:**
```python
# GOOD: Same fact name across entities
{"entity": "A", "fact": "status", "value": "active"}
{"entity": "B", "fact": "status", "value": "inactive"}

# BAD: Different fact names for same concept
{"entity": "A", "fact": "status", "value": "active"}
{"entity": "B", "fact": "state", "value": "inactive"}
```

## Examples

### Example 1: Code Metrics
```python
add_observations(
    workspace="project",
    graph_id="codebase",
    observations=[
        {"entity": "AuthController", "fact": "line_count", "value": "320"},
        {"entity": "AuthController", "fact": "method_count", "value": "12"},
        {"entity": "AuthController", "fact": "complexity", "value": "medium"},
        {"entity": "AuthController", "fact": "test_coverage", "value": "90"}
    ]
)
```

### Example 2: Security Analysis
```python
add_observations(
    workspace="project",
    graph_id="security_audit",
    observations=[
        {"entity": "UserInput", "fact": "sanitization", "value": "none"},
        {"entity": "UserInput", "fact": "risk_level", "value": "high"},
        {"entity": "TokenValidator", "fact": "algorithm", "value": "HS256"},
        {"entity": "TokenValidator", "fact": "risk_level", "value": "low"}
    ]
)
```

### Example 3: Performance Metrics
```python
add_observations(
    workspace="project",
    graph_id="performance",
    observations=[
        {"entity": "DatabaseQuery", "fact": "avg_time_ms", "value": "150"},
        {"entity": "DatabaseQuery", "fact": "max_time_ms", "value": "450"},
        {"entity": "CacheLayer", "fact": "hit_rate", "value": "85"},
        {"entity": "CacheLayer", "fact": "size_mb", "value": "512"}
    ]
)
```

## Best Practices

1. **Consistent Naming**: Use same fact names across similar entities
2. **Structured Values**: Use consistent value formats ("high"/"medium"/"low" vs "1"/"2"/"3")
3. **Queryable Design**: Think about how you'll query the data
4. **Batch Addition**: Add related observations together
5. **Meaningful Facts**: Facts should provide useful information

## Common Workflow

```python
# 1. Create entities
create_entities(entities=[...])

# 2. Create relations
create_relations(relations=[...])

# 3. Add observations
add_observations(observations=[...])

# 4. Query by observations
results = search_nodes(
    criteria={"fact": "complexity", "value": "high"}
)
```

## Updating Observations

To update an observation:

```python
# Option 1: Delete and re-add
delete_observations(observations=[
    {"entity": "A", "fact": "complexity"}
])
add_observations(observations=[
    {"entity": "A", "fact": "complexity", "value": "new_value"}
])

# Option 2: Add with new value (may create duplicate)
# Check implementation behavior
```

## Related Functions

- **create_entities** - Create entities to observe
- **search_nodes** - Query by observations
- **delete_observations** - Remove observations

---

## search_nodes {#search-nodes}

**Tool Type**: Knowledge Graph Function

## Function Name

`search_nodes`

## Purpose

Queries knowledge graph entities based on criteria such as type, observations, or relationships. The primary way to find and retrieve specific entities.

## Usage

```python
# Search by entity type
search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"type": "class"}
)

# Search by observation
search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"fact": "complexity", "value": "high"}
)

# Search by relationship
search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"relation_to": "RatingEngine", "relation_type": "depends_on"}
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Graph identifier |
| criteria | object | Yes | N/A | Search criteria dictionary |

## Search Criteria Types

### 1. By Entity Type
```python
criteria={"type": "class"}
# Returns: All entities with type="class"
```

### 2. By Entity Name
```python
criteria={"name": "PremiumCalculator"}
# Returns: Entity with exact name match
```

### 3. By Observation Fact
```python
criteria={"fact": "complexity", "value": "high"}
# Returns: All entities where complexity="high"
```

### 4. By Relationship (What Entity Relates To)
```python
criteria={"relation_to": "RatingEngine", "relation_type": "depends_on"}
# Returns: All entities that depend_on RatingEngine
```

### 5. By Relationship (What Relates To Entity)
```python
criteria={"relation_from": "ModuleX", "relation_type": "contains"}
# Returns: All entities that ModuleX contains
```

## Output

Returns list of matching entity objects:
```json
[
  {
    "name": "EntityA",
    "type": "class",
    "observations": [
      {"fact": "complexity", "value": "high"},
      {"fact": "line_count", "value": "450"}
    ],
    "relations_from": [...],
    "relations_to": [...]
  }
]
```

## When to Use

**✅ Use This Function When:**
- Finding entities by properties
- Discovering dependencies
- Filtering by criteria
- Building query-based analyses

**❌ Don't Use This Function When:**
- Know exact entity names (use **get_nodes**)
- Need complete graph (use **get_knowledge_graph**)

## Query Examples

### Example 1: Find High-Complexity Classes
```python
complex_classes = search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"type": "class", "fact": "complexity", "value": "high"}
)

for cls in complex_classes:
    print(f"{cls['name']}: {cls['observations']}")
```

### Example 2: Find Dependencies
```python
# What does PremiumCalculator depend on?
dependencies = search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={
        "relation_from": "PremiumCalculator",
        "relation_type": "depends_on"
    }
)

print(f"PremiumCalculator depends on: {[d['name'] for d in dependencies]}")
```

### Example 3: Find Dependents
```python
# What depends on RatingEngine?
dependents = search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={
        "relation_to": "RatingEngine",
        "relation_type": "depends_on"
    }
)

print(f"Things depending on RatingEngine: {[d['name'] for d in dependents]}")
```

### Example 4: Find by Multiple Criteria
```python
# Find critical security classes
critical = search_nodes(
    workspace="project",
    graph_id="security_audit",
    criteria={
        "type": "class",
        "fact": "security_rating",
        "value": "critical"
    }
)
```

### Example 5: Module Contents
```python
# What's in this module?
contents = search_nodes(
    workspace="project",
    graph_id="structure",
    criteria={
        "relation_from": "billing_engine",
        "relation_type": "contains"
    }
)

print(f"Module contains: {[c['name'] for c in contents]}")
```

## Common Query Patterns

### Pattern 1: Impact Analysis
```python
# "If I change X, what's affected?"

# Step 1: Find what depends on X
direct_deps = search_nodes(
    criteria={"relation_to": "X", "relation_type": "depends_on"}
)

# Step 2: For each dependent, find their dependents (transitive)
all_affected = []
for dep in direct_deps:
    indirect = search_nodes(
        criteria={"relation_to": dep['name'], "relation_type": "depends_on"}
    )
    all_affected.extend(indirect)
```

### Pattern 2: Bottleneck Detection
```python
# "What has the most dependencies?"

all_classes = search_nodes(criteria={"type": "class"})

dependency_counts = {}
for cls in all_classes:
    deps = search_nodes(
        criteria={"relation_from": cls['name'], "relation_type": "depends_on"}
    )
    dependency_counts[cls['name']] = len(deps)

# Sort by dependency count
bottlenecks = sorted(dependency_counts.items(), key=lambda x: x[1], reverse=True)
```

### Pattern 3: Quality Analysis
```python
# "Show all problematic components"

high_complexity = search_nodes(
    criteria={"fact": "complexity", "value": "high"}
)

low_coverage = search_nodes(
    criteria={"fact": "test_coverage", "value": "low"}
)

problems = set(high_complexity) & set(low_coverage)  # Intersection
```

## Best Practices

1. **Specific Criteria**: More specific criteria = faster queries
2. **Combine Results**: Use Python to combine multiple search results
3. **Cache Results**: For repeated queries, cache search results
4. **Progressive Refinement**: Start broad, then narrow with additional criteria

## Performance Considerations

```python
# EFFICIENT: Specific criteria
search_nodes(criteria={"type": "class", "fact": "security_rating", "value": "critical"})

# LESS EFFICIENT: Very broad search
search_nodes(criteria={"type": "class"})  # Returns all classes
```

## Common Workflows

### Workflow 1: Dependency Analysis
```python
# 1. Find target entity
target = search_nodes(criteria={"name": "PremiumCalculator"})[0]

# 2. Find dependencies
deps = search_nodes(
    criteria={"relation_from": "PremiumCalculator", "relation_type": "depends_on"}
)

# 3. Analyze each dependency
for dep in deps:
    details = get_nodes(
        workspace="project",
        graph_id="codebase",
        entity_names=[dep['name']]
    )
```

### Workflow 2: Security Audit
```python
# 1. Find critical components
critical = search_nodes(criteria={"fact": "security_rating", "value": "critical"})

# 2. For each, find what depends on it
for comp in critical:
    dependents = search_nodes(
        criteria={"relation_to": comp['name'], "relation_type": "depends_on"}
    )
    print(f"{comp['name']} is used by {len(dependents)} components")
```

## Related Functions

- **get_nodes** - Get specific entities by name
- **get_knowledge_graph** - Get complete graph
- **create_entities** - Create searchable entities
- **add_observations** - Add searchable facts

---

## get_nodes {#get-nodes}

**Tool Type**: Knowledge Graph Function

## Function Name

`get_nodes`

## Purpose

Retrieves specific entities from a knowledge graph by their exact names, including all their observations and relationships.

## Usage

```python
get_nodes(
    workspace="project",
    graph_id="codebase_structure",
    entity_names=["PremiumCalculator", "RatingEngine", "PolicyValidator"]
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Graph identifier |
| entity_names | list | Yes | N/A | List of entity names to retrieve |

## Output

Returns list of complete entity objects:
```json
[
  {
    "name": "PremiumCalculator",
    "type": "class",
    "observations": [
      {"fact": "complexity", "value": "high"},
      {"fact": "security_rating", "value": "critical"}
    ],
    "relations_from": [
      {"to": "RatingEngine", "type": "depends_on"}
    ],
    "relations_to": [
      {"from": "billing_engine", "type": "contains"}
    ],
    "created_at": "..."
  }
]
```

## When to Use

**✅ Use This Function When:**
- Know exact entity names
- Need complete entity details
- Retrieving specific set of entities
- Following up on search results

**❌ Don't Use This Function When:**
- Don't know entity names (use **search_nodes**)
- Need to search by criteria (use **search_nodes**)
- Want all entities (use **get_knowledge_graph**)

## Examples

### Example 1: Get Single Entity
```python
entities = get_nodes(
    workspace="project",
    graph_id="codebase",
    entity_names=["PremiumCalculator"]
)

entity = entities[0]
print(f"Name: {entity['name']}")
print(f"Type: {entity['type']}")
print(f"Observations: {entity['observations']}")
```

### Example 2: Get Multiple Entities
```python
entities = get_nodes(
    workspace="project",
    graph_id="codebase",
    entity_names=[
        "PremiumCalculator",
        "RatingEngine",
        "PolicyValidator"
    ]
)

for entity in entities:
    print(f"{entity['name']}: {len(entity['observations'])} facts")
```

### Example 3: Follow-Up After Search
```python
# 1. Search for high-complexity classes
complex = search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"fact": "complexity", "value": "high"}
)

# 2. Get complete details for first result
details = get_nodes(
    workspace="project",
    graph_id="codebase",
    entity_names=[complex[0]['name']]
)
```

## What You Get Back

### Complete Entity Information

**Entity Properties:**
- name: Entity identifier
- type: Entity classification
- created_at: Creation timestamp

**Observations:**
All facts about the entity:
```python
"observations": [
    {"fact": "complexity", "value": "high"},
    {"fact": "line_count", "value": "450"},
    {"fact": "security_rating", "value": "critical"}
]
```

**Relations From:**
Relationships where this entity is the source:
```python
"relations_from": [
    {"to": "RatingEngine", "type": "depends_on"},
    {"to": "PolicyValidator", "type": "depends_on"}
]
# PremiumCalculator depends_on RatingEngine
```

**Relations To:**
Relationships where this entity is the target:
```python
"relations_to": [
    {"from": "billing_engine", "type": "contains"}
]
# billing_engine contains PremiumCalculator
```

## Common Workflows

### Workflow 1: Entity Detail View
```python
# Get entity
entity = get_nodes(
    workspace="project",
    graph_id="codebase",
    entity_names=["PremiumCalculator"]
)[0]

# Display comprehensive view
print(f"=== {entity['name']} ===")
print(f"Type: {entity['type']}")

print("\nProperties:")
for obs in entity['observations']:
    print(f"  {obs['fact']}: {obs['value']}")

print("\nDepends On:")
for rel in entity['relations_from']:
    if rel['type'] == 'depends_on':
        print(f"  - {rel['to']}")

print("\nContained In:")
for rel in entity['relations_to']:
    if rel['type'] == 'contains':
        print(f"  - {rel['from']}")
```

### Workflow 2: Batch Retrieval
```python
# Get multiple entities at once
entity_names = ["ClassA", "ClassB", "ClassC", "ClassD"]

entities = get_nodes(
    workspace="project",
    graph_id="codebase",
    entity_names=entity_names
)

# Process batch
for entity in entities:
    # Analyze each...
    pass
```

### Workflow 3: Relationship Following
```python
# 1. Get starting entity
start = get_nodes(entity_names=["StartEntity"])[0]

# 2. Find what it depends on
dep_names = [rel['to'] for rel in start['relations_from'] if rel['type'] == 'depends_on']

# 3. Get those entities
dependencies = get_nodes(entity_names=dep_names)

# 4. Analyze dependencies
for dep in dependencies:
    print(f"{dep['name']}: {dep['observations']}")
```

## Performance

**Efficient:**
```python
# Get multiple entities in single call
get_nodes(entity_names=["A", "B", "C", "D"])
```

**Less Efficient:**
```python
# Multiple separate calls
get_nodes(entity_names=["A"])
get_nodes(entity_names=["B"])
get_nodes(entity_names=["C"])
get_nodes(entity_names=["D"])
```

## Handling Missing Entities

```python
entities = get_nodes(entity_names=["Exists", "DoesNotExist"])

# Check results
for name in ["Exists", "DoesNotExist"]:
    found = any(e['name'] == name for e in entities)
    if not found:
        print(f"{name} not found in graph")
```

## Best Practices

1. **Batch Retrieval**: Get multiple entities in single call
2. **Cache Results**: Store retrieved entities if using repeatedly
3. **Error Handling**: Check if expected entities were returned
4. **Relationship Following**: Use relations to discover related entities

## Comparison with search_nodes

| Use Case | Function | Why |
|----------|----------|-----|
| Know exact names | **get_nodes** | Faster, direct retrieval |
| Find by criteria | **search_nodes** | Flexible querying |
| Get X, Y, and Z | **get_nodes** | Specific retrieval |
| Find all high-complexity | **search_nodes** | Criteria-based |

## Related Functions

- **search_nodes** - Find entities by criteria
- **get_knowledge_graph** - Get entire graph
- **create_entities** - Create entities to retrieve

---

## delete_entities {#delete-entities}

**Tool Type**: Knowledge Graph Function

## Function Name

`delete_entities`

## Purpose

Removes entities from a knowledge graph along with all their observations and relationships.

## Usage

```python
delete_entities(
    workspace="project",
    graph_id="codebase_structure",
    entity_names=["ObsoleteClass", "DeprecatedModule"]
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Graph identifier |
| entity_names | list | Yes | N/A | List of entity names to delete |

## Behavior

**⚠️ WARNING**: Deleting an entity also removes:
- All observations about the entity
- All relationships FROM the entity
- All relationships TO the entity

This operation cannot be undone.

## When to Use

**✅ Use This Function When:**
- Entity is obsolete or incorrect
- Cleaning up test data
- Removing deprecated components from graph
- Restructuring graph and removing old entities

**❌ Don't Use This Function When:**
- Uncertain about deletion impact
- Might need entity information later
- Just want to remove observations (use **delete_observations**)
- Just want to remove relationships (use **delete_relations**)

## Examples

### Example 1: Remove Deprecated Entity
```python
delete_entities(
    workspace="project",
    graph_id="codebase",
    entity_names=["DeprecatedCalculator"]
)
```

### Example 2: Clean Up Test Data
```python
delete_entities(
    workspace="project",
    graph_id="test_graph",
    entity_names=["TestEntity1", "TestEntity2", "TestEntity3"]
)
```

### Example 3: Remove Duplicates
```python
# Found duplicate entity created by mistake
delete_entities(
    workspace="project",
    graph_id="codebase",
    entity_names=["DuplicateClass"]
)
```

## Cascading Effects

When you delete an entity, ALL related data is removed:

```python
# Before deletion:
Entity "ClassA":
  - observations: complexity=high, lines=450
  - relations_from: depends_on ClassB
  - relations_to: contained_in ModuleX

# After deletion of ClassA:
# ❌ Entity ClassA removed
# ❌ All observations removed
# ❌ Relation "ClassA depends_on ClassB" removed
# ❌ Relation "ModuleX contains ClassA" removed
```

## Safety Check Before Deletion

```python
# 1. Get entity details
entity = get_nodes(
    workspace="project",
    graph_id="codebase",
    entity_names=["ClassToDelete"]
)[0]

# 2. Review what will be lost
print(f"Entity: {entity['name']}")
print(f"Observations: {len(entity['observations'])}")
print(f"Relations from: {len(entity['relations_from'])}")
print(f"Relations to: {len(entity['relations_to'])}")

# 3. Check impact on other entities
dependents = search_nodes(
    workspace="project",
    graph_id="codebase",
    criteria={"relation_to": "ClassToDelete"}
)
print(f"Will affect {len(dependents)} other entities")

# 4. Confirm then delete
delete_entities(
    workspace="project",
    graph_id="codebase",
    entity_names=["ClassToDelete"]
)
```

## Batch Deletion

Delete multiple entities at once:

```python
obsolete = ["OldClass1", "OldClass2", "DeprecatedModule"]

delete_entities(
    workspace="project",
    graph_id="codebase",
    entity_names=obsolete
)
```

## Alternative: Keep for History

Consider if deletion is necessary, or if you should just mark as deprecated:

```python
# Instead of deleting:
delete_entities(entity_names=["OldClass"])

# Consider this:
add_observations(observations=[
    {"entity": "OldClass", "fact": "status", "value": "deprecated"},
    {"entity": "OldClass", "fact": "deprecated_date", "value": "2024-01-15"}
])

# Then query excludes deprecated:
active = search_nodes(criteria={
    "type": "class",
    # Filter out deprecated in post-processing
})
active = [e for e in active if not any(
    obs['fact'] == 'status' and obs['value'] == 'deprecated'
    for obs in e['observations']
)]
```

## When Deletion IS Appropriate

- **Test data** that's no longer needed
- **Duplicate entities** created by mistake
- **Incorrect information** that shouldn't be preserved
- **Major restructure** where old data is misleading

## Best Practices

1. **Verify First**: Use get_nodes to confirm entity exists
2. **Check Impact**: Use search_nodes to see what references it
3. **Batch When Possible**: Delete related entities together
4. **Consider Alternatives**: Mark as deprecated instead of deleting
5. **Document Reasons**: If deleting, note why in project logs

## Common Pitfall

```python
# ❌ DANGER: Deleting key entity breaks graph structure
delete_entities(entity_names=["CoreModule"])
# Many other entities had relations to CoreModule - now broken references

# ✅ SAFER: Check dependents first
dependents = search_nodes(criteria={"relation_to": "CoreModule"})
if len(dependents) > 0:
    print(f"WARNING: {len(dependents)} entities reference CoreModule")
    # Decide if deletion is appropriate
```

## Related Functions

- **get_nodes** - Verify entity before deleting
- **search_nodes** - Check impact before deleting
- **delete_relations** - Delete only relationships
- **delete_observations** - Delete only facts

---

## delete_relations {#delete-relations}

**Tool Type**: Knowledge Graph Function

## Function Name

`delete_relations`

## Purpose

Removes specific relationships between entities in a knowledge graph while preserving the entities themselves.

## Usage

```python
delete_relations(
    workspace="project",
    graph_id="codebase_structure",
    relations=[
        {
            "from": "ClassA",
            "to": "ClassB",
            "type": "depends_on"
        },
        {
            "from": "ModuleX",
            "to": "ClassA",
            "type": "contains"
        }
    ]
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Graph identifier |
| relations | list | Yes | N/A | List of relations to delete |

### Relation Object Structure

```json
{
  "from": "EntityA",          // Required: Source entity
  "to": "EntityB",            // Required: Target entity
  "type": "relation_type"     // Required: Relationship type
}
```

## Behavior

- Removes ONLY the specified relationships
- Entities remain in graph
- Observations remain on entities
- Other relationships remain intact

## When to Use

**✅ Use This Function When:**
- Relationship was created in error
- Dependency no longer exists
- Refactoring changed relationships
- Need to correct graph structure

**❌ Don't Use This Function When:**
- Want to remove entire entity (use **delete_entities**)
- Want to remove observations (use **delete_observations**)

## Examples

### Example 1: Correct Dependency
```python
# Remove incorrect dependency
delete_relations(
    workspace="project",
    graph_id="codebase",
    relations=[
        {"from": "ClassA", "to": "ClassB", "type": "depends_on"}
    ]
)

# Add correct dependency
create_relations(
    workspace="project",
    graph_id="codebase",
    relations=[
        {"from": "ClassA", "to": "ClassC", "type": "depends_on"}
    ]
)
```

### Example 2: Refactoring
```python
# After refactoring, ClassA no longer depends on ClassB
delete_relations(
    workspace="project",
    graph_id="dependencies",
    relations=[
        {"from": "ClassA", "to": "ClassB", "type": "depends_on"}
    ]
)
```

### Example 3: Batch Removal
```python
# Remove multiple outdated relationships
delete_relations(
    workspace="project",
    graph_id="codebase",
    relations=[
        {"from": "A", "to": "B", "type": "depends_on"},
        {"from": "A", "to": "C", "type": "depends_on"},
        {"from": "A", "to": "D", "type": "depends_on"}
    ]
)
```

## Precision Required

Relations are identified by ALL three properties:

```python
# These are DIFFERENT relations:
{"from": "A", "to": "B", "type": "depends_on"}   # Relation 1
{"from": "A", "to": "B", "type": "calls"}        # Relation 2
{"from": "B", "to": "A", "type": "depends_on"}   # Relation 3 (reverse direction)

# To delete Relation 1, you must specify exact match:
delete_relations(relations=[
    {"from": "A", "to": "B", "type": "depends_on"}
])
# This will NOT delete Relation 2 or 3
```

## Direction Matters

Relations are directional:

```python
# Delete "A depends_on B"
delete_relations(relations=[
    {"from": "A", "to": "B", "type": "depends_on"}
])

# Does NOT delete "B depends_on A" (opposite direction)
# Must explicitly delete reverse if needed:
delete_relations(relations=[
    {"from": "B", "to": "A", "type": "depends_on"}
])
```

## Safety Check Before Deletion

```python
# 1. Get current relations
entity = get_nodes(
    workspace="project",
    graph_id="codebase",
    entity_names=["ClassA"]
)[0]

print("Current relations:")
for rel in entity['relations_from']:
    print(f"  {rel['to']} ({rel['type']})")

# 2. Identify what to delete
# 3. Delete specific relations
delete_relations(
    workspace="project",
    graph_id="codebase",
    relations=[
        {"from": "ClassA", "to": "ObsoleteClass", "type": "depends_on"}
    ]
)

# 4. Verify deletion
updated = get_nodes(entity_names=["ClassA"])[0]
print("After deletion:")
for rel in updated['relations_from']:
    print(f"  {rel['to']} ({rel['type']})")
```

## What Remains After Deletion

```python
# Before:
ClassA:
  - observations: complexity=high
  - relations_from: depends_on ClassB, depends_on ClassC
  - relations_to: contained_in ModuleX

# Delete one relation:
delete_relations(relations=[
    {"from": "ClassA", "to": "ClassB", "type": "depends_on"}
])

# After:
ClassA:
  - observations: complexity=high  # ✅ Still here
  - relations_from: depends_on ClassC  # ✅ Other relations remain
  - relations_to: contained_in ModuleX  # ✅ Still here

ClassB:
  # ✅ Still exists in graph, unaffected
```

## Batch Deletion Patterns

### Pattern 1: Remove All Dependencies from Entity
```python
# Get all dependencies
entity = get_nodes(entity_names=["ClassA"])[0]
deps_to_remove = [
    {"from": "ClassA", "to": rel['to'], "type": "depends_on"}
    for rel in entity['relations_from']
    if rel['type'] == 'depends_on'
]

# Delete all
delete_relations(relations=deps_to_remove)
```

### Pattern 2: Remove Specific Type of Relations
```python
# Remove all "calls" relationships involving ClassA
entity = get_nodes(entity_names=["ClassA"])[0]

calls_to_remove = [
    {"from": "ClassA", "to": rel['to'], "type": "calls"}
    for rel in entity['relations_from']
    if rel['type'] == 'calls'
]

delete_relations(relations=calls_to_remove)
```

## Best Practices

1. **Verify Before Deleting**: Use get_nodes to see current relations
2. **Precise Specification**: Specify exact from/to/type
3. **Batch When Possible**: Delete related relations together
4. **Update After Changes**: Reflect refactoring in graph
5. **Document Reasons**: Note why relations changed

## Common Pitfall

```python
# ❌ WRONG: Trying to delete by partial match
delete_relations(relations=[
    {"from": "ClassA", "type": "depends_on"}  # Missing 'to'
])
# This won't work - must specify all three fields

# ✅ CORRECT: Full specification
delete_relations(relations=[
    {"from": "ClassA", "to": "ClassB", "type": "depends_on"}
])
```

## Related Functions

- **create_relations** - Create relationships to delete
- **get_nodes** - View relations before deleting
- **search_nodes** - Find relations by criteria
- **delete_entities** - Delete entire entities

---

## delete_observations {#delete-observations}

**Tool Type**: Knowledge Graph Function

## Function Name

`delete_observations`

## Purpose

Removes specific facts/observations from entities in a knowledge graph while preserving the entities and their relationships.

## Usage

```python
delete_observations(
    workspace="project",
    graph_id="codebase_structure",
    observations=[
        {
            "entity": "PremiumCalculator",
            "fact": "outdated_metric"
        },
        {
            "entity": "RatingEngine",
            "fact": "temp_note"
        }
    ]
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| workspace | string | Yes | N/A | Workspace name |
| graph_id | string | Yes | N/A | Graph identifier |
| observations | list | Yes | N/A | List of observations to delete |

### Observation Delete Object Structure

```json
{
  "entity": "EntityName",     // Required: Entity name
  "fact": "property_name"     // Required: Fact to remove
}
```

Note: You specify entity and fact, not the value. All observations with that entity+fact combination are removed.

## Behavior

- Removes ONLY the specified observations
- Entity remains in graph
- Relationships remain intact
- Other observations remain intact

## When to Use

**✅ Use This Function When:**
- Observation was incorrect
- Metric or fact is outdated
- Correcting information without recreating entity
- Removing temporary notes or markers

**❌ Don't Use This Function When:**
- Want to remove entire entity (use **delete_entities**)
- Want to remove relationships (use **delete_relations**)
- Want to update value (delete then re-add with **TOOL-024**)

## Examples

### Example 1: Remove Outdated Metric
```python
delete_observations(
    workspace="project",
    graph_id="codebase",
    observations=[
        {"entity": "ClassA", "fact": "old_complexity_score"}
    ]
)
```

### Example 2: Remove Temporary Markers
```python
delete_observations(
    workspace="project",
    graph_id="analysis",
    observations=[
        {"entity": "ServiceX", "fact": "temp_flag"},
        {"entity": "ServiceY", "fact": "debug_note"}
    ]
)
```

### Example 3: Correct Information
```python
# Remove incorrect observation
delete_observations(
    workspace="project",
    graph_id="codebase",
    observations=[
        {"entity": "Calculator", "fact": "complexity"}
    ]
)

# Add correct observation
add_observations(
    workspace="project",
    graph_id="codebase",
    observations=[
        {"entity": "Calculator", "fact": "complexity", "value": "medium"}
    ]
)
```

## What Gets Deleted

```python
# Entity has multiple observations:
PremiumCalculator:
  - complexity: high
  - security_rating: critical
  - line_count: 450
  - temp_note: review_needed

# Delete specific fact:
delete_observations(observations=[
    {"entity": "PremiumCalculator", "fact": "temp_note"}
])

# Result:
PremiumCalculator:
  - complexity: high              # ✅ Remains
  - security_rating: critical     # ✅ Remains
  - line_count: 450               # ✅ Remains
  # temp_note removed
```

## Deleting All Values for a Fact

When you delete by entity + fact, ALL observations with that fact are removed:

```python
# Entity has:
ClassA:
  - complexity: high
  - complexity: medium  # Duplicate fact with different value

# Delete by fact:
delete_observations(observations=[
    {"entity": "ClassA", "fact": "complexity"}
])

# Result: BOTH complexity observations removed
ClassA:
  # No complexity observations remain
```

## Safety Check Before Deletion

```python
# 1. Get current observations
entity = get_nodes(
    workspace="project",
    graph_id="codebase",
    entity_names=["ClassA"]
)[0]

print("Current observations:")
for obs in entity['observations']:
    print(f"  {obs['fact']}: {obs['value']}")

# 2. Identify what to delete
# 3. Delete specific observations
delete_observations(
    workspace="project",
    graph_id="codebase",
    observations=[
        {"entity": "ClassA", "fact": "outdated_metric"}
    ]
)

# 4. Verify deletion
updated = get_nodes(entity_names=["ClassA"])[0]
print("After deletion:")
for obs in updated['observations']:
    print(f"  {obs['fact']}: {obs['value']}")
```

## What Remains After Deletion

```python
# Before:
ClassA:
  - observations: complexity=high, security=critical, temp=value
  - relations_from: depends_on ClassB
  - relations_to: contained_in ModuleX

# Delete one observation:
delete_observations(observations=[
    {"entity": "ClassA", "fact": "temp"}
])

# After:
ClassA:
  - observations: complexity=high, security=critical  # ✅ Other obs remain
  - relations_from: depends_on ClassB  # ✅ Relations remain
  - relations_to: contained_in ModuleX  # ✅ Relations remain
# ✅ Entity still exists
```

## Batch Deletion

Delete multiple observations at once:

```python
delete_observations(
    workspace="project",
    graph_id="codebase",
    observations=[
        {"entity": "ClassA", "fact": "temp_metric"},
        {"entity": "ClassB", "fact": "temp_metric"},
        {"entity": "ClassC", "fact": "debug_flag"}
    ]
)
```

## Update Pattern: Delete and Re-Add

To update an observation value:

```python
# Step 1: Delete old value
delete_observations(observations=[
    {"entity": "ClassA", "fact": "complexity"}
])

# Step 2: Add new value
add_observations(observations=[
    {"entity": "ClassA", "fact": "complexity", "value": "medium"}
])
```

## Batch Update Pattern

```python
# Remove all old complexity ratings
entities = search_nodes(criteria={"type": "class"})

to_delete = [
    {"entity": e['name'], "fact": "complexity"}
    for e in entities
]

delete_observations(observations=to_delete)

# Re-analyze and add new ratings
# ... analysis code ...

add_observations(observations=new_ratings)
```

## Common Use Cases

### Case 1: Clean Up Temporary Data
```python
# After analysis complete, remove working notes
temp_facts = ["temp_note", "debug_flag", "analysis_marker"]

all_entities = search_nodes(criteria={"type": "class"})

to_remove = []
for entity in all_entities:
    for fact in temp_facts:
        if any(obs['fact'] == fact for obs in entity['observations']):
            to_remove.append({"entity": entity['name'], "fact": fact})

delete_observations(observations=to_remove)
```

### Case 2: Correct Outdated Metrics
```python
# Remove old metric
delete_observations(observations=[
    {"entity": "ServiceX", "fact": "old_performance_score"}
])

# Add new metric
add_observations(observations=[
    {"entity": "ServiceX", "fact": "performance_score", "value": "85"}
])
```

## Best Practices

1. **Verify First**: Use get_nodes to see current observations
2. **Batch Deletions**: Remove multiple related observations together
3. **Update Pattern**: Delete old, then add new for updates
4. **Clean Up**: Remove temporary observations after analysis
5. **Precision**: Specify exact entity and fact names

## Common Pitfall

```python
# ❌ WRONG: Trying to delete by value
delete_observations(observations=[
    {"entity": "ClassA", "fact": "complexity", "value": "high"}
])
# Value field is ignored - ALL complexity observations deleted

# ✅ CORRECT: Delete by entity + fact
delete_observations(observations=[
    {"entity": "ClassA", "fact": "complexity"}
])
# Then re-add with correct value if needed
```

## Related Functions

- **add_observations** - Add observations to delete
- **get_nodes** - View observations before deleting
- **search_nodes** - Find entities with specific observations
- **delete_entities** - Delete entire entities
