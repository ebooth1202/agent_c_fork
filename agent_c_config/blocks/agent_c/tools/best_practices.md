## Best Practices

### 1. **Use Type Hints**
Type hints are essential for schema generation:
```python
# Good
def my_tool(self, city: str, days: int = 3) -> str:
    pass

# Bad - loses type information
def my_tool(self, city, days=3):
    pass
```

### 2. **Write Clear Docstrings**
Docstrings become the agent's guide:
```python
@tool()
def search(self, query: str, limit: int = 10) -> str:
    """
    Search for items matching the query.  # Brief, clear description
    
    Use this when the user asks to find or search for something.
    Results are ranked by relevance.  # Additional context
    
    Args:
        query: The search term or phrase to look for
        limit: Maximum number of results to return (1-100)
    """
```

### 3. **Handle Errors Gracefully**
Return error messages as strings rather than raising exceptions:
```python
@tool()
async def get_data(self, context: InteractionContext, id: str) -> str:
    try:
        data = await fetch_data(id)
        return format_data(data)
    except NotFoundError:
        return f"No data found for ID: {id}"
    except APIError as e:
        return f"API error: {str(e)}"
```

### 4. **Use Caching Wisely**
- User cache (`user.tool_cache()`) for session-specific data
- Tool cache (`context.tool_cache`) for persistent data
- Consider cache expiration for time-sensitive data

### 5. **Make Tools Atomic**
Each tool should do one thing well:
```python
# Good - atomic operations
@tool()
def search_repos(self, query: str): pass

@tool()
def get_repo_details(self, owner: str, repo: str): pass

# Bad - too much in one tool
@tool()
def handle_github(self, action: str, **kwargs): pass
```

### 6. **Provide Rich Context in Blocks**
Use instruction blocks to guide the agent:
```markdown
## When to Use This Tool

Use `search_documents` when:
- User asks to find or search for information
- User references "looking for" or "find me"
- User wants to explore available documents

Do NOT use when:
- User is just asking a general question
- Information is already in conversation history
```