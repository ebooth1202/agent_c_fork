# TOOL-057: AgentTeamTools

**Category**: Tools  
**Type**: Toolset

## Overview

Communicate and coordinate with other specialized agents in the Agent C ecosystem, enabling cross-agent collaboration and expertise sharing.

## Core Concept

Agent Team Tools enable your agent to request assistance from other agents with specialized capabilities, different knowledge bases, or complementary skills.

## Clone vs Team Agents

### Agent Clones (AgentCloneTools)
- Temporary instances of YOUR agent
- Same knowledge and capabilities
- Fresh context, focused tasks
- Disposable

### Team Agents (AgentTeamTools)
- Different agents with different specializations
- Different knowledge, skills, training
- Persistent agents (not clones)
- Collaborative

## When to Use Team Tools

**✅ Good For:**
- Need expertise you don't have
- Accessing different knowledge bases
- Specialized skill requirements
- Cross-functional collaboration
- Diverse perspectives on problems

**❌ Not Ideal For:**
- Tasks within your capabilities (do directly)
- Need your context (use clones instead)
- Simple operations

## Available Functions

| Function | Purpose |
|----------|---------|
| **ateam_oneshot** | Single request to team agent |
| **ateam_chat** | Conversational session with team agent |

## Common Use Cases

### Use Case 1: Domain Expertise
```python
# You're analyzing code, need security expertise
result = ateam_oneshot(
    request="Review this auth implementation for security issues: [code]",
    agent_key="security_specialist"
)
```

### Use Case 2: Specialized Knowledge
```python
# Need database optimization advice
result = ateam_oneshot(
    request="Analyze these slow queries and recommend optimizations",
    agent_key="database_expert"
)
```

### Use Case 3: Different Perspective
```python
# Get UX perspective on API design
result = ateam_oneshot(
    request="Review this API design from user experience perspective",
    agent_key="ux_specialist"
)
```

## Workflow Patterns

### Pattern 1: Expert Consultation
```python
# 1. Do initial analysis yourself
analysis = analyze_code()

# 2. Consult specialist for specific aspect
security_review = ateam_oneshot(
    request=f"Security review of: {analysis['findings']}",
    agent_key="security_expert"
)

# 3. Synthesize insights
final_report = combine(analysis, security_review)
```

### Pattern 2: Division of Labor
```python
# Different agents handle different parts
frontend_analysis = ateam_oneshot(
    request="Analyze frontend components",
    agent_key="frontend_specialist"
)

backend_analysis = ateam_oneshot(
    request="Analyze backend services",
    agent_key="backend_specialist"
)

# Synthesize findings
complete_analysis = synthesize([frontend_analysis, backend_analysis])
```

### Pattern 3: Iterative Collaboration
```python
# Start conversation with specialist
session_id = ateam_chat(
    message="I'm designing a caching strategy. Here's the context: [...]",
    agent_key="architecture_specialist"
)['session_id']

# Iterate on solution
ateam_chat(
    message="What about using Redis for session data?",
    session_id=session_id
)

ateam_chat(
    message="How would this handle failover?",
    session_id=session_id
)
```

## Available Agents

Common agent specializations (example):
- `security_specialist` - Security analysis
- `performance_expert` - Performance optimization
- `architecture_specialist` - System design
- `database_expert` - Database optimization
- `frontend_specialist` - UI/UX expertise
- `backend_specialist` - Backend services

*Note: Actual available agents depend on your Agent C configuration*

## Best Practices

### 1. Provide Complete Context
```python
# ✅ Good
ateam_oneshot(
    request="""
    Review this authentication implementation:
    
    File: //project/src/auth.py
    Lines: 45-120
    
    Context: JWT-based auth for REST API
    Concern: Token validation logic
    
    Question: Is this secure against replay attacks?
    """,
    agent_key="security_specialist"
)

# ❌ Poor
ateam_oneshot(
    request="Is this secure?",
    agent_key="security_specialist"
)
```

### 2. Specific Questions
```python
# ✅ Specific
"What caching strategy would work best for this read-heavy API with 10K requests/min?"

# ❌ Vague
"How do I make this faster?"
```

### 3. Appropriate Expertise
```python
# ✅ Right agent for task
ateam_oneshot(
    request="Optimize these SQL queries",
    agent_key="database_expert"
)

# ❌ Wrong agent
ateam_oneshot(
    request="Optimize these SQL queries",
    agent_key="frontend_specialist"  # Wrong expertise
)
```

## Integration with Other Tools

### With Planning Tools
```python
# Create plan
wsp_create_plan(plan_id="architecture_review")

# Delegate to team agents
security = ateam_oneshot(request="Security review", agent_key="security_expert")
performance = ateam_oneshot(request="Performance review", agent_key="perf_expert")

# Update plan with findings
wsp_update_task(
    task_id="security_task",
    completed=True,
    completion_report=security
)
```

### With Knowledge Graphs
```python
# Get insights from specialist
insights = ateam_oneshot(
    request="Identify architectural patterns in this codebase",
    agent_key="architecture_specialist"
)

# Store in knowledge graph
for pattern in insights['patterns']:
    create_entities(entities=[
        {"name": pattern['name'], "type": "pattern"}
    ])
```

## vs Agent Clone Tools

| Aspect | Clone Tools | Team Tools |
|--------|-------------|------------|
| **Agent Type** | Same agent (you) | Different agent |
| **Capabilities** | Your capabilities | Their capabilities |
| **Knowledge** | Your knowledge | Their knowledge |
| **Use For** | Parallel work, context management | Expertise, specialization |

## Example: Comprehensive Code Review

```python
# You do structural analysis
structure = analyze_codebase()

# Security specialist reviews security
security = ateam_oneshot(
    request=f"Security review: {structure}",
    agent_key="security_specialist"
)

# Performance expert reviews performance
performance = ateam_oneshot(
    request=f"Performance review: {structure}",
    agent_key="performance_expert"
)

# Architecture specialist reviews design
architecture = ateam_oneshot(
    request=f"Architecture review: {structure}",
    agent_key="architecture_specialist"
)

# You synthesize all perspectives
final_review = synthesize_reviews([
    structure,
    security,
    performance,
    architecture
])
```

## Related Tools

- **AgentCloneTools** - For creating clones of your agent
- **WorkspacePlanningTools** - Coordinate multi-agent work

## Note on Individual Functions

Individual function documentation for this toolset (ateam_oneshot, ateam_chat) is not currently available in the source files. Refer to the overview above for usage patterns and examples.
