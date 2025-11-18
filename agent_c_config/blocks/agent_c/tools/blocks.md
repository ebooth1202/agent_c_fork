## Instruction Blocks

Instruction blocks allow you to provide additional guidance to the agent about how to use your tools, separate from the code.  Tools which tp provide additional instruction or dynamic data should use them


### Default Block Paths

If not specified, instruction blocks are auto-generated:

**For ToolSources:**
```
blocks/tools/{provider}/{tool_source_name}/agent_instructions.md
blocks/tools/{provider}/{tool_source_name}/user_instructions.md
```

**For individual tools:**
```
blocks/tools/{provider}/{tool_source_name}/{tool_name}_agent_instructions.md
```

Example for `WeatherTools` with provider `"open"`:
- Source agent instructions: `blocks/tools/open/weather/agent_instructions.md`
- Tool agent instructions: `blocks/tools/open/weather/get_current_agent_instructions.md`

### Block Templates

Blocks support Jinja-like template syntax:

**`blocks/tools/open/weather/agent_instructions.md`:**
```markdown
# Weather Tool Instructions

You have access to weather tools for {\{ context.meta.user_name }\}.

Current agent: {\{ context.current_agent.name }\}

## Usage Guidelines

- Always verify the city name before calling weather tools
- Use `get_current` for immediate weather
- Use `get_forecast` for planning purposes

{\{ blocks/tools/open/weather/additional_context }\}
```

### Providing Data to Templates

Override `populate_render_variables()` to provide custom data:

```python
class WeatherTools(ToolSource):
    def populate_render_variables(self, data: Dict[str, Any]):
        """Add custom variables for block templates."""
        data["api_status"] = "operational"
        data["supported_regions"] = ["US", "EU", "Asia"]
        data["last_update"] = datetime.now().isoformat()
```

These variables become available in your blocks:
```markdown
API Status: {\{ api_status }\}
Supported Regions: {\{ supported_regions | join(", ") }\}
```

### Block storage

Blocks are stored in `//project/agent_c_config/blocks` so to look up a block on disk, we just prepend the config folder to the block ID.