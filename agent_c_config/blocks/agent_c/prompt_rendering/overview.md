# Prompt Rendering System Overview

## What Is the Prompt Rendering System?

The Agent C prompt rendering system is a powerful Jinja-like templating engine that allows you to create **dynamic, context-aware agent prompts**. It enables you to:

- **Collapsable / Explainable regions** under agent control via the `toggle` tool.
- **Conditionally include** instructions based on user properties, session state, or configuration
- **Reuse instruction fragments** across multiple agents and tools via the block system
- **Adapt agent behavior** dynamically using state machines
- **Manage context windows efficiently** through progressive disclosure
- **Access runtime information** like user data, workspaces, and tool availability

## Core Concepts

### 1. Templates

Templates are text files (usually Markdown) with embedded expressions:

```markdown
You are a helpful assistant for ^{^{ context.chat_user.user_name ^}^}.

^{^% if context.chat_user.groups.contains("admin") ^%^}
  You have administrator privileges.
^{^% endif ^%^}
```

### 2. Expressions

Three types of expressions:

- **`^{^{ expression ^}^}`** - Variable substitution and value expressions
- **`^{^% statement ^%^}`** - Control flow (if/for) and statement expressions
- **`^{^~ async_expr ^~^}`** - Async operations (rarely needed)

### 3. Blocks

Reusable instruction fragments stored as separate files:

```markdown
^{^{ blocks/core/instructions ^}^}
^{^{ blocks/tools/workspace/guidelines ^}^}
```

### 4. Context

The `context` object provides access to runtime information:

```markdown
User: ^{^{ context.chat_user.user_name ^}^}
Session: ^{^{ context.chat_session.session_name ^}^}
Workspace: ^{^{ context.chat_session.active_workspace.name ^}^}
```

### 5. Multi-Pass Rendering

The system renders templates in multiple passes:

1. Load the main template
2. Evaluate expressions and load referenced blocks
3. If new expressions were introduced, repeat step 2
4. Render tool instructions (with automatic deduplication)
5. Output final prompt

This allows blocks to reference other blocks, creating a recursive rendering system.

## How It All Fits Together

```
Agent Config (YAML)
    ↓
Main Template with Expressions
    ↓
PromptBuilder Renders (multi-pass)
    ↓ (loads blocks, evaluates expressions)
Agent Instructions + Tool Instructions
    ↓
Final System Prompt → Agent
```