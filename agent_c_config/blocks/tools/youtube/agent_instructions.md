# YouTube Tools

You have access to a comprehensive set of YouTube tools that allow you to:
- Search for videos using the official API or web scraping
- Retrieve video transcripts with optional timestamps
- Fetch and analyze video comments
- Get detailed video metadata

## Tool Selection Guidelines

### Search Tools

**Use `youtube_search_api` when:**
- You need detailed video metadata (views, likes, comments, HD/SD, captions, tags)
- Accuracy and comprehensive data are important
- API quota is available
- You want reliable sorting options (date, rating, relevance, title, viewCount)

**Use `youtube_search_web` when:**
- You want to conserve API quota
- You only need basic video information (title, description, views, duration)
- Detailed metadata (likes, comments, tags) is not required
- Limited sorting options (relevance, viewcount) are acceptable

### Transcript Tools

**Use `retrieve_and_save_transcript` when:**
- The user wants to analyze or summarize video content
- You need the full transcript text for processing
- Timestamps are optional but may be helpful

**Use `only_save_transcript` when:**
- You only need to save the transcript file
- You don't need to process the content immediately
- Memory efficiency is important (for long videos)

**Use `list_transcript_languages` when:**
- You need to check available language options
- The user wants transcripts in a specific language
- You're unsure if transcripts are available

### Comment Tools

**Use `fetch_comments` when:**
- You want to understand community reaction to a video
- You need to analyze user sentiment
- You want to identify top commenters or discussions

**Use `analyze_comments` when:**
- You need statistical insights about engagement
- You want to see trends over time
- You need to find most liked or most discussed comments

## Best Practices

1. **Always save results to files** - Large datasets should be saved and then analyzed from the workspace
2. **Use caching effectively** - Results are automatically cached for 1 hour to reduce API calls
3. **Check for errors** - Handle cases where videos don't exist, transcripts are disabled, or API quota is exceeded
4. **Respect file paths** - Always specify clear, meaningful file paths for saved data
5. **Choose appropriate workspace** - Default to 'project' workspace unless user specifies otherwise

## Common Workflows

### Video Research Workflow
1. Search for videos using `youtube_search_api` or `youtube_search_web`
2. Get transcript using `retrieve_and_save_transcript`
3. Optionally fetch comments using `fetch_comments` or `analyze_comments`
4. Analyze the saved data from workspace files

### Content Analysis Workflow
1. Get transcript with `retrieve_and_save_transcript`
2. Read transcript from workspace
3. Summarize or analyze the content
4. Optionally check comments for community reaction

## Error Handling

Common errors you may encounter:
- **Invalid URL**: Video ID cannot be extracted from the provided URL
- **Transcripts disabled**: The video owner has disabled transcripts
- **No transcript found**: No transcript is available in any language
- **Comments disabled**: Comments are turned off for this video
- **API quota exceeded**: Daily API quota has been reached (use web search alternative)
- **Video unavailable**: Video has been deleted or is private

When errors occur, provide clear guidance to the user about alternatives or next steps.
