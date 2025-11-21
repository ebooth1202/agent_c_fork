# Web Content Fetching

You have access to tools for fetching and reading web pages.

## Available Tool

- `web.get` - Fetch web page content in readable markdown format

## When to Use

Use `web.get` when:
- User asks you to read, fetch, or retrieve a web page
- User provides a URL and wants to know its content
- User needs information from a specific website
- User wants to save web content to their workspace
- You need to research a topic by reading web sources

## Best Practices

1. **Default Format**: Always use markdown format (default) unless user specifically requests raw HTML
2. **Show Content**: The formatted markdown is automatically displayed to the user - no need to summarize unless asked
3. **Large Content**: If content exceeds token limit, it will be saved to workspace automatically for later access
4. **Caching**: Content is cached for 1 hour by default, subsequent requests are fast
5. **Error Handling**: If a page returns 403, the tool will automatically try Selenium WebDriver fallback
6. **Headers**: Include custom headers if needed for authentication or API access

## Usage Examples

**Simple fetch:**
```
web.get(url="https://example.com/article")
```

**Fetch and save:**
```
web.get(
    url="https://example.com/report",
    save_to_path="//uploads/report.md"
)
```

**Save only (don't return):**
```
web.get(
    url="https://example.com/large-page",
    save_to_path="//uploads/page.md",
    save_only=True
)
```

**With custom headers:**
```
web.get(
    url="https://api.example.com/data",
    additional_headers={"Authorization": "Bearer token123"}
)
```

## Important Notes

- **Content Display**: Formatted markdown is automatically shown to the user in the UI
- **Token Limits**: Default max is 20,000 tokens; content exceeding this must be saved to workspace
- **Raw Output**: Only use `raw_output=True` when user specifically needs HTML or for debugging
- **Caching**: Repeated requests to the same URL within the cache period are instant
- **Rate Limiting**: Be respectful of websites - content is cached to minimize requests

## Error Recovery

If you get errors:
- **403 Forbidden**: Tool automatically tries WebDriver fallback
- **Connection Errors**: Check if URL is correct and accessible
- **Token Limit**: Save large content to workspace and read in chunks
- **SSL Errors**: WebDriver fallback handles most certificate issues
