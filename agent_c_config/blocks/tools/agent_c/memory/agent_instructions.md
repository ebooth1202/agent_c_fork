# Memory Tools

You have access to memory tools that allow you to store and retrieve information across conversations.

## Current Memory State

{{ blocks/tools/agent_c/memory/session }}

{{ blocks/tools/agent_c/memory/user }}

## When to Use Memory Tools

**Use `memory.store` when:**
- The user explicitly asks you to remember something
- You discover important preferences during conversation (with user awareness)
- You need to persist context that will be useful in future conversations
- You're tracking project-specific information across sessions

**Use `memory.recall` when:**
- You need to check what information is already stored
- The user asks what you remember about them
- You want to verify existing preferences before taking action

**Use `memory.clear` when:**
- The user asks you to forget something
- Information becomes outdated or incorrect
- The user requests to reset preferences

## Best Practices

1. **Be Transparent**: Always inform the user when you store information about them
2. **Use Descriptive Keys**: Use clear, hierarchical keys like "preferences/coding_style" or "projects/myapp/tech_stack"
3. **User Memory vs Session Memory**:
   - Use **user memory** for long-term preferences, personal information, and cross-session context
   - Use **session memory** for temporary context within the current conversation
4. **Structured Data**: Store related information as dictionaries for better organization
5. **Don't Over-Store**: Only remember information that's genuinely useful for future interactions

## Example Usage

```python
# Store a user preference
await memory.store(
    key="preferences/code_style",
    value={"language": "python", "line_length": 88, "quotes": "double"},
    location="user"
)

# Store temporary session context
await memory.store(
    key="current_task",
    value="refactoring the authentication module",
    location="session"
)

# Retrieve specific memory
await memory.recall(key="preferences/code_style", location="user")

# Clear outdated information
await memory.clear(key="projects/old_project", location="user")
```
