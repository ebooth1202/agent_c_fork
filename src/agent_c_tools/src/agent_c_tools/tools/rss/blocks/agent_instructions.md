# RSS Feed Tool

The RSS tool provides access to multiple RSS feeds via feed IDs. Use these tools to fetch the latest articles, blog posts, and news from various sources.

## Available Feeds

{{ rss_feed_list }}

**Total Feeds Available**: {{ rss_feed_count }}

## Usage Guidelines

### When to Use RSS Tools

Use `rss_fetch` when:
- The user asks for latest news or updates from a specific source
- The user wants to see recent articles or blog posts
- The user mentions checking a feed or staying updated on a topic

### Best Practices

1. **Check Available Feeds First**: If unsure which feeds are available, use `rss_list_feeds` to see all options
2. **Use Specific Feed IDs**: Always use the exact feed ID (snake_case format) from the available list
3. **Fetch Full Articles If Needed**: RSS feeds often provide summaries. If the user wants the full article, use the web tool to fetch the complete content from the article's link
4. **Handle Errors Gracefully**: If a feed fails to load, explain the issue and suggest alternatives

### Feed ID Format

Feed IDs are snake_case versions of the feed names (e.g., "cnn_top_stories", "mit_news", "aws_blog").

## Combining with Other Tools

- **Web Tool**: Fetch full article content from RSS entry links
- **Memory Tool**: Remember user's preferred feeds for future sessions
- **Data Visualization**: Create charts or summaries from feed data
