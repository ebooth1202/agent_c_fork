# Agent C Core Architecture Overview

## 1. Overall Architecture

Agent C is framework for rapid development of agent toos and agents.

  ```
  ┌─────────────────┐      ┌──────────────────┐      ┌───────────────────┐
  │                 │      │                  │      │                   │
  │   Agent Layer   │──────▶  Prompt System   │──────▶   LLM Providers   │
  │                 │      │                  │      │                   │
  └─────────┬───────┘      └──────────────────┘      └───────────────────┘
            │                                                 ▲
            │                                                 │
            ▼                                                 │
  ┌─────────────────┐      ┌──────────────────┐               │
  │                 │      │                  │               │
  │  Tooling System │◀─────│  Event System    │◀──────────────┘
  │                 │      │                  │
  └─────────────────┘      └────────┬─────────┘
                                    │
                                    ▼
                            ┌──────────────────┐
                            │                  │
                            │ Session Manager  │
                            │                  │
                            └──────────────────┘
  ```

## 2. Key Subsystems

### 2.1 Agent Runtime
The agent runtime layer provides the core abstractions for interacting with LLM providers:
Location: `//core/src/agent_c/agent_runtimes`

- The `models` subtree contains the definitions for the data and events used during interactions
- The `runtimes` subtree contains the actual agent runtimes
  - `src/agent_c/agent_runtimes/runtimes/base.py` contains  `BaseAgentRuntime`: An abstract base class that defines the common interface for all agents
  - Implementation-specific agents (e.g., `ClaudeAgentRuntime`, `GPTAgentRuntime`) that handle provider-specific details
- Runtimes are stateless.
  - All data needed for an interaction is provided via the `InteractionContext` (`src/agent_c_core/src/agent_c/agent_runtimes/models/interaction_context.py`)

### 2.2 Prompt System
The tree `src/agent_c/prompt_rendering` contains our "Instruction Block" prompt rendering system. 

{{ agent_c_config/blocks/agent_c/tools/blocks }}

### 2.4 Tooling System
The tree `src/agent_c_core/src/agent_c/tools` contains the classes for our tooling system.

{{ blocks/agent_c/tools/arch_overview}}