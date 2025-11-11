import yaml
from typing import List, Dict, Any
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

class Example:
    example_str: str = "This is an example string."
    example_list: List[str] = [ 'apple', 'banana', 'cherry' ]
    example_key_value: Dict[str, Any] = { 'name': 'example', 'value': 42  }
    example_nested: Dict[str, Any] = { 'level1': { 'level2': { 'level3': 'deep value' } } }

    def __format__(self, format_spec):
        if format_spec == "md":
            res = f"""
***Example Data Class**

**string**: {self.example_str}

**list**: {as_markdown(self.example_list)}

**key value**: {as_markdown(self.example_key_value)}

**nested**: {as_markdown(self.example_nested)}
                    """
            return res

        return super().__format__(format_spec)



async def main():
    example = Example()
    print(f"{example:md}")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

