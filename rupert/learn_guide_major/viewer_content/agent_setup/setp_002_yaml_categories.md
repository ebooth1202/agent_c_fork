# SETP-002: YAML Categories

**Category**: Agent Setup  
**ID**: SETP-002

## Overview

Categories are a list of strings in your agent YAML that control visibility and team relationships. They determine whether an agent appears in the UI, and which other agents it can communicate with directly.

## Content

### Basic Structure

```yaml
category:
  - "domo"                    # System category
  - "project_design_team"     # Project identifier
  - "solution_architect"      # Role type
```

### Special System Categories

| Category | Purpose | Effect |
|----------|---------|--------|
| `domo` | User-facing agent | **Required** to appear in UI dropdown |
| `assist` or `agent_assist` | Helper agent | NOT shown in UI, for agent-to-agent use |
| `realtime` | Voice-optimized | Must also include `domo` |

**Critical Rule**: Only agents with `domo` in their categories appear in the UI selector dropdown. This is how you control which agents users can directly interact with.

### Team Formation Through Categories

Include another agent's key in categories to enable direct communication:

```yaml
# Aria's categories
category:
  - "agent_assist"
  - "douglas_project_orchestrator"  # Aria can work with Douglas
  - "vera_test_strategist"          # Aria can work with Vera
  - "mason_csharp_craftsman"        # Aria can work with Mason
```

When you include another agent's key in your categories, you're saying: "This agent can communicate directly with me using AgentTeamTools."

### Category Organization Rules

**Order Matters (Least to Most Specific)**:
- System categories first (`domo`, `assist`, `realtime`)
- Project/domain identifiers next
- Role/specialty descriptors
- Other agent keys for team formation

**Example Pattern**:
```yaml
category:
  - "domo"                    # System: User-facing
  - "default"                 # Project: General purpose
  - "assistant"               # Role: Assistant type
```

## Key Rules

1. **UI Visibility**: Only agents with `domo` appear in UI selector
2. **Ordering**: Categories ordered from most to least general
3. **Team Formation**: Include other agent keys to form teams
4. **Descriptive**: Use descriptive categories for organization
5. **Purpose-Driven**: Each category serves a specific purpose

## Examples

### Example 1: User-Facing Agent
```yaml
# General-purpose agent users interact with directly
category:
  - "domo"
  - "default"
```

### Example 2: Team Specialist
```yaml
# Specialist that doesn't appear in UI, works with team
category:
  - "agent_assist"
  - "design_team"
  - "orchestrator_name"  # Links to team lead
```

### Example 3: Multi-Team Agent
```yaml
# Agent that collaborates with multiple other agents
category:
  - "agent_assist"
  - "rex_requirements_miner"    # Can work with Rex
  - "aria_workflow_architect"   # Can work with Aria
  - "douglas_legacyapp_orchestrator"  # Reports to Douglas
```

### Example 4: Voice-Enabled User Agent
```yaml
# Agent optimized for voice interaction
category:
  - "domo"        # Must have domo for UI access
  - "realtime"    # Voice optimization
  - "assistant"
```

## Common Pitfalls

- ❌ **Forgetting `domo`**: Agent won't appear in UI dropdown
- ❌ **Wrong Order**: Putting specific categories before general ones
- ❌ **Missing Team Keys**: Forgetting to include other agent keys for team communication
- ❌ **Typos in Keys**: Misspelling another agent's key breaks team formation

## Best Practices

- ✅ Always include `domo` for user-facing agents
- ✅ Use `agent_assist` for behind-the-scenes specialists
- ✅ Order categories from general to specific
- ✅ Include all team member keys for direct communication
- ✅ Use descriptive category names for clarity
- ✅ Keep category lists concise and purposeful

## Related Items

- **SETP-001: Agent Configuration** - Overall configuration overview
- **SETP-003: YAML File Anatomy** - Where categories fit in file structure
- **SETP-015: Agent Type Patterns** - How categories differ by agent type
