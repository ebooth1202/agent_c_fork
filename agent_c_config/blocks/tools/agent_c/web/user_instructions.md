# Web Content Fetching

This tool allows the agent to fetch and read web pages, converting them into clean, readable markdown format.

## What It Does

- Fetches web pages from any URL
- Converts HTML to clean, readable markdown
- Extracts main content (removes ads, sidebars, etc.)
- Caches content for faster repeated access
- Can save web content to your workspace
- Handles authentication headers if needed

## Why Use It

- **Research**: Read articles, documentation, and web content
- **Data Gathering**: Collect information from multiple websites
- **Content Archiving**: Save web pages to your workspace
- **API Access**: Fetch data from web APIs with custom headers
- **Accessibility**: Read web content in clean text format

## Example Uses

- "Read the content of this article: https://example.com/article"
- "Fetch this documentation page and save it to my workspace"
- "What does this webpage say about quantum computing?"
- "Get the latest news from this URL"
- "Save all these blog posts to my research folder"

## Features

- **Automatic Formatting**: Converts messy HTML to clean markdown
- **Smart Extraction**: Uses readability algorithms to get main content
- **Fallback Handling**: If a site blocks requests, uses browser simulation
- **Caching**: Repeated requests are instant (1 hour cache)
- **Workspace Integration**: Save content directly to your files

## Limitations

- Some websites block automated access
- JavaScript-heavy sites may not render fully
- Very large pages may exceed token limits (but can be saved to workspace)
- Dynamic content loaded by JavaScript may not be captured
- Paywalled or login-required content may not be accessible

## Tips for Best Results

- Provide full URLs including `https://`
- For large articles, ask to save to workspace first
- If content seems incomplete, it may need browser rendering
- Cached content is 1 hour old by default
