## Complete Toolset Example

Here's a complete example with async methods, context usage, caching, etc.

```python
from agent_c.tools import Toolset, agentc_tool
from agent_c.tools.dependacy_spec import DependencySpec
from agent_c.agent_runtimes.models.interaction_context import import InteractionContext
from typing import Optional


class GitHubTools(Toolset):
    """
    Tools for interacting with GitHub repositories.
    Requires a GitHub personal access token.
    """
    dependencies=[DependencySpec(package="httpx", spec=">=0.27,<1")]
    
    def _api_token(self, context: InteractionContext):      
        return context.chat_user.tool_config(self.name).get('GITHUB_API_TOKEN', context.chat_user.get_env('GITHUB_API_TOKEN'))
    
    def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
        """Provide API status for templates."""
        data["github_api_available"] = self._api_token(context) is not None
        data["rate_limit_remaining"] = self._get_rate_limit()
    
    @agentc_tool()
    async def search_repos(
        self, 
        context: InteractionContext,
        query: str,
        language: Optional[str] = None,
        limit: int = 5
    ) -> str:
        """
        Search GitHub repositories by query.
        
        Args:
            query: Search query string
            language: Optional programming language filter
            limit: Maximum number of results (default: 5)
        """
        try:
            import aiohttp
        except ImportError:
            context.send_tool_error(self.name, f":::warning\nInOrder to use the {self.name} tool, aiohttp must be installed on the system")
            return "Error: User must install aiohttp"
        
        api_token = self._api_token(context)
        if api_token is None:
            context.send_tool_error(self.name, f":::warning\nInOrder to use the {self.name} tool, `GITHUB_API_TOKEN` must me provided in the environment")
            return "Error: User missing **GITHUB_API_TOKEN**"
        
        # Use user cache for recent searches
        cache = context.chat_user.tool_cache(self)
        cache_key = f"search:{query}:{language}"
        
        if cache_key in cache:
            return cache[cache_key]
        
        # Build search query
        search = query
        if language:
            search += f" language:{language}"
        
        # Call GitHub API
        async with aiohttp.ClientSession() as session:
            async with session.get(
                "https://api.github.com/search/repositories",
                params={"q": search, "per_page": limit},
                headers={"Authorization": f"token {self.api_token}"}
            ) as response:
                data = await response.json()
        
        # Format results
        results = []
        for repo in data.get("items", [])[:limit]:
            results.append(
                f"- **{repo['full_name']}** ({repo['stargazers_count']} ⭐)\n"
                f"  {repo['description']}\n"
                f"  {repo['html_url']}"
            )
        
        result = "\n\n".join(results)
        
        # Cache for this user
        cache[cache_key] = result
        
        return result
  
    
    def _get_rate_limit(self) -> int:
        """Helper method (not a tool)."""
        # This would call GitHub API to check rate limit
        return 5000
```

**Corresponding instruction block (`blocks/tools/agent_c/github/agent_instructions.md`):**

```markdown
# GitHub Tools

You have access to GitHub repository tools with {{ rate_limit_remaining }} API calls remaining.

## Available Tools

- `github.search_repos`: Find repositories by query

## Best Practices

1. Always search before requesting specific repo info
2. Use language filters to narrow results
3. Format repository information clearly for the user
4. Respect rate limits - cache aggressively

{{ blocks/tools/agent_c/github/examples }}
```

Additional examples of alternative ways of declaring tools, for non-sourced tools and adpating existing classes can be found at `//project/examples/tools_example.py`