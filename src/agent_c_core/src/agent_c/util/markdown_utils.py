import re
import yaml
from typing import List, Dict, Any, Tuple
from pydantic import BaseModel



def as_markdown(v: Any) -> str:
    """Convert the input to a markdown string representation."""
    if isinstance(v, str):
        return v
    elif isinstance(v, BaseModel):
        return as_markdown(v.model_dump(mode='json'))
    elif isinstance(v, list):
        return "\n" + "\n".join(f"- {as_markdown(item)}" for item in v)
    elif isinstance(v, dict):
        # If the dictionary values are non collection types, format in a single line key valeu pairs
        # otherwise, yaml dump the dict
        found_collection = False
        for value in v.values():
            if isinstance(value, (list, dict, set)):
                found_collection = True
                break
        if found_collection:
            yaml_str = yaml.dump(v, allow_unicode=True, sort_keys=True, indent=2)
            return f"\n```yaml\n{yaml_str}```\n"

        return "\n" + "\n".join(f"- **{key}**: {as_markdown(value)}" for key, value in v.items())
    else:
        try:
            return f"{v:md}"
        except ValueError:
            return str(v)


def extract_code_blocks(
        markdown_text: str,
        block_types: List[str]
) -> Tuple[str, Dict[str, List[str]]]:
    """
    Extract and remove specific code block types from markdown text.

    Args:
        markdown_text: The markdown string to process
        block_types: List of code block types to extract (e.g., ['description', 'python'])

    Returns:
        Tuple of (modified_text, extracted_blocks)
        - modified_text: The markdown with specified blocks removed
        - extracted_blocks: Dict mapping block type to list of extracted content

    Example:
        text = '''
        ---
        do the thing.

        ```description
        this tells them to do the thing
        ```
        '''

        modified, blocks = extract_code_blocks(text, ['description'])
        # blocks = {'description': ['this tells them to do the thing']}
    """
    extracted = {block_type: [] for block_type in block_types}
    modified_text = markdown_text

    for block_type in block_types:
        # Pattern to match code blocks of the specified type
        # Captures content between ```block_type and ```
        pattern = rf'```{re.escape(block_type)}\s*\n(.*?)```'

        # Find all matches
        matches = re.finditer(pattern, modified_text, re.DOTALL)

        # Extract content and store
        for match in matches:
            content = match.group(1).rstrip('\n')
            extracted[block_type].append(content)

        # Remove the blocks from the text
        modified_text = re.sub(pattern, '', modified_text, flags=re.DOTALL)

    # Clean up any extra blank lines that might result from removal
    modified_text = re.sub(r'\n{3,}', '\n\n', modified_text)

    return modified_text.strip(), extracted


def extract_single_code_block(
        markdown_text: str,
        block_type: str
) -> Tuple[str, str]:
    """
    Convenience function to extract a single code block type.

    Returns:
        Tuple of (modified_text, extracted_content)
        If multiple blocks of the same type exist, only the first is returned.
    """
    modified, extracted = extract_code_blocks(markdown_text, [block_type])
    content = extracted[block_type][0] if extracted[block_type] else ""
    return modified, content


