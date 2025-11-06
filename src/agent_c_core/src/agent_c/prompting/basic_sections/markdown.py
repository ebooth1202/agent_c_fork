from agent_c.prompting.prompt_section import PromptSection


class MarkdownFormattingSection(PromptSection):
    """
    # Markdown Formatting Guide
    The user interface supports full Markdown rendering with many exetensions.
    - Collapsible sections - using syntax identical to GitHub.
    - Tables - using syntax identical to GitHub.
    - Full syntax highlighting for code blocks - using syntax identical to GitHub.
    - LaTeX math rendering - using standard LaTeX math syntax delimited by `$$`
    - Mermaid diagrams - using standard Mermaid syntax in a mermaid code block.
    - Alerts - note, tip, important, warning, caution - using syntax like below.

    ```markdown
    :::important
    ⚡ This is an **important** alert. Use it for crucial information users need to know.
    **Critical**: Make sure to backup your data before proceeding with the upgrade
    :::
    ```

    Important! ALWAYS use a language specifier for code blocks, e.g., ```python, ```javascript, ```bash, etc.

    CRITICAL: Use alerts to draw attention to important information, warnings, or tips.

    Note: IF a user asks about how to format markdown use `workspace_render_media` to show them `//project/docs/markdown_examples.md`.
    """
