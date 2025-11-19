# SETP-001: Agent Configuration

**Category**: Agent Setup  
**ID**: SETP-001

## Overview

Agent configuration in Agent C is managed through YAML files that define an agent's identity, capabilities, behavior, and relationships. This overview introduces the key components of agent configuration and serves as the foundation for understanding how agents are created and structured.

## Content

Every agent in Agent C is defined by a YAML configuration file that controls:
- **Identity**: Who the agent is (key, name, description)
- **Capabilities**: What tools the agent can access
- **Behavior**: How the agent thinks and responds (model, parameters)
- **Relationships**: How the agent interacts with users and other agents
- **Persona**: The agent's expertise, rules, and personality

### Core Configuration Components

The agent YAML file contains several critical sections:

1. **Header Information**: Version, key, name, model
2. **Tools**: List of tool suites the agent can use
3. **Agent Parameters**: Behavior configuration (type, token budgets)
4. **Metadata**: Template variables for persona (prompt_metadata)
5. **Categories**: Visibility and team relationships
6. **Persona**: The agent's complete identity and expertise

### Configuration Files Location

Agent YAML files are typically stored in a designated agents directory within your project structure. Each agent has its own `.yaml` file named descriptively to indicate its purpose.

### Configuration Workflow

1. **Define Identity**: Choose unique key and display name
2. **Select Model**: Determine which Claude model powers the agent
3. **Configure Behavior**: Set thinking budget and response limits
4. **Assign Tools**: Grant access to necessary tool suites
5. **Set Categories**: Control visibility and team formation
6. **Write Persona**: Define expertise, rules, and behavior

## Key Concepts

- **YAML Format**: Agent configuration uses YAML for human-readable structure
- **Declarative Design**: You declare what the agent is, not how it operates
- **Modular Tools**: Tools are assigned as suites, not individual functions
- **Category System**: Controls UI visibility and team relationships
- **Persona-Driven**: The persona section is where agent capability lives

## Why This Matters

Proper agent configuration is fundamental to creating effective AI agents. A well-configured agent:
- Has clear identity and purpose
- Operates within appropriate constraints
- Can access the tools it needs
- Integrates properly with teams
- Behaves predictably and reliably

## Configuration Best Practices

- **Unique Keys**: Always use descriptive, unique keys (lowercase with underscores)
- **Clear Names**: Display names should immediately convey the agent's role
- **Appropriate Models**: Match model capability to agent's complexity
- **Tool Necessity**: Only grant access to tools the agent actually needs
- **Category Precision**: Use categories deliberately for visibility control

## Related Items

- **SETP-002: YAML Categories** - Understanding the category system
- **SETP-003: YAML File Anatomy** - Complete file structure breakdown
- **SETP-004: YAML Structure Basics** - YAML formatting fundamentals
- **SETP-005: prompt_metadata** - Template variables for personas
- **SETP-007: Persona Structure Blueprint** - How to write effective personas
- **SETP-015: Agent Type Patterns** - Common agent configuration patterns
- **SETP-016: budget_tokens vs max_tokens** - Understanding token configuration
