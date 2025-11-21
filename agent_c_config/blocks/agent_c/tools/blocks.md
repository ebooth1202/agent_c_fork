## Instruction Blocks

Instruction blocks allow you to provide additional guidance to the agent about how to use your tools, separate from the code.  Tools which tp provide additional instruction or dynamic data should use them


### Block Paths

- System Blocks are stored in `//project/agent_c_config/blocks`.
- Workspace blocks are stored in  `//[workspace]/.agent_c/blocks`.
- Their path from `blocks` on minus the extension becomes their key  
- They are stored as either markdown or YAML  

### Default Block Keys
If not specified, instruction blocks are auto-generated:

**For ToolSources:**
```
blocks/tools/{provider}/{tool_source_name}/agent_instructions
blocks/tools/{provider}/{tool_source_name}/user_instructions
```

**For individual tools:**
```
blocks/tools/{provider}/{tool_source_name}/{tool_name}_agent_instructions
```

Example for `WeatherTools` with provider `"open"`:
- Source agent instructions: `blocks/tools/open/weather/agent_instructions`
- Tool agent instructions: `blocks/tools/open/weather/get_current_agent_instructions`

### Block Templates

Blocks support Jinja-like template syntax:

**`blocks/tools/open/weather/agent_instructions`:**
```markdown
# Weather Tool Instructions

You have access to weather tools for {\^{ context.meta.user_name }\^}.

Current agent: {\^{ context.current_agent.name }\^}

## Usage Guidelines

- Always verify the city name before calling weather tools
- Use `get_current` for immediate weather
- Use `get_forecast` for planning purposes

{\^{ blocks/tools/open/weather/additional_context }\^}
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
API Status: {\^{ api_status }\^}
Supported Regions: {\^{ supported_regions | join(", ") }\^}
```
