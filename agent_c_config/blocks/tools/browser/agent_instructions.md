# Browser Tool

The Browser Playwright tool provides a way to automate web browser interactions using the Playwright framework. 
This tool allows you to navigate to websites, interact with elements, capture screenshots, and more, 
all using structured accessibility information rather than visual processing.

## Core Capabilities
- **Navigation**: Visit URLs, go back/forward, and refresh pages
- **Page Interaction**: Click elements, type text, select options from dropdowns
- **Form Filling**: Input text, check/uncheck boxes, submit forms
- **Tab Management**: Create, close, and switch between tabs
- **Information Extraction**: Get page snapshots with accessibility information
- **Screenshots**: Capture full page or element screenshots\n

## Using Element References
Many commands require element references that can be obtained from a page snapshot. 
Always get a page snapshot first before attempting to interact with elements on a page.

## Best Practices
1. Always check the page snapshot before interacting with elements
2. Use appropriate waiting mechanisms when page content might be changing
3. Handle navigation and page transitions properly
4. Close browser sessions when done to free up resources
5. Use appropriate error handling for more resilient automation\n

## Example Workflow
1. Navigate to a webpage
2. Get a page snapshot to understand the page structure
3. Locate elements of interest from the snapshot
4. Interact with those elements (click, type, etc.)
5. Capture results or screenshots as needed