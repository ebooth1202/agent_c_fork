# TOOL-050: ReverseEngineeringTools

**Category**: Tools  
**ID**: TOOL-050  
**Type**: Toolset

## Overview

Advanced codebase analysis tools for deep structural understanding, dependency mapping, and architectural insights. ReverseEngineeringTools provides capabilities for systematic code exploration beyond simple file reading.

## Core Capabilities

- **Tree Analysis**: Analyze directory structures and file organization
- **Source Analysis**: Deep inspection of source code patterns
- **Query Interface**: Ask questions about analyzed codebases
- **Architectural Insights**: Understand system design and organization

## When to Use This Suite

**✅ Good For:**
- Large codebase analysis
- Architecture understanding
- Dependency discovery
- System-wide pattern detection
- Reverse engineering unfamiliar code

**❌ Not Ideal For:**
- Simple file operations (use **TOOL-001: WorkspaceTools**)
- Single entity extraction (use **TOOL-042: AceProtoTools**)
- Structured knowledge storage (use **TOOL-018: WorkspaceKnowledgeTools**)

## Available Functions

| ID | Function | Purpose |
|----|----------|---------|
| **TOOL-051** | analyze_tree | Analyze directory structure and organization |
| **TOOL-052** | analyze_source | Deep source code analysis |
| **TOOL-053** | query_analysis | Query analyzed codebases |

## Analysis Workflow

```
Step 1: analyze_tree
         ↓
    Understand structure

Step 2: analyze_source
         ↓
    Deep dive into code

Step 3: query_analysis
         ↓
    Ask questions about findings
```

## Common Use Cases

### Use Case 1: New Codebase Exploration
```python
# 1. Analyze structure
tree_analysis = analyze_tree(
    path="//project/src"
)

# 2. Analyze key modules
source_analysis = analyze_source(
    path="//project/src/core"
)

# 3. Query findings
results = query_analysis(
    query="What are the main components?"
)
```

### Use Case 2: Dependency Analysis
```python
# Analyze source for dependencies
analysis = analyze_source(
    path="//project/src",
    focus="dependencies"
)

# Query dependency chain
deps = query_analysis(
    query="What depends on module X?"
)
```

## Integration with Other Tools

### With Knowledge Graphs
```python
# Analyze codebase
analysis = analyze_source(path="//project/src")

# Store findings in knowledge graph
for entity in analysis['entities']:
    create_entities(entities=[
        {"name": entity['name'], "type": entity['type']}
    ])
```

### With Planning Tools
```python
# Analyze to plan refactoring
analysis = analyze_tree(path="//project/src")

# Create refactoring plan
wsp_create_plan(title="Refactoring based on analysis")

for module in analysis['modules']:
    wsp_create_task(
        title=f"Refactor {module['name']}",
        context=f"Complexity: {module['complexity']}"
    )
```

## Best Practices

1. **Start with Tree Analysis**: Understand structure before diving deep
2. **Target Analysis**: Focus on specific areas rather than entire codebase
3. **Iterative Approach**: Analyze, query, refine, repeat
4. **Store Findings**: Use knowledge graphs to persist discoveries

## Comparison with Other Tools

| Tool | Use For | Depth |
|------|---------|-------|
| **workspace_tree** | Quick structure view | Shallow |
| **AceProtoTools** | Entity extraction | Medium |
| **ReverseEngineeringTools** | Deep analysis | Deep |

## Related Tools

- **TOOL-001: WorkspaceTools** - Basic file operations
- **TOOL-042: AceProtoTools** - Entity-level analysis
- **TOOL-018: WorkspaceKnowledgeTools** - Store findings

## Related Techniques

- **TECH-001: Two-Pass Analysis System** - Systematic analysis approach

## Note on Individual Functions

Individual function documentation for this toolset (TOOL-051 through TOOL-053) is not currently available in the source files. Refer to the overview above for usage patterns and examples.
