### The ChatUser and tools.

The ChatUser provides several things of interest to tools:

```python
user_name: str 
email: Optional[str] 
first_name: Optional[str] 
last_name: Optional[str]
runtime_factory: Optional['RuntimeFactoryUserAdapter'] # provides access oo agent runtimes for tools to make completion calls
metadata: Dict[str, Any]  # Anything in this is available in the `data` dictionary for prompt rendering
get_env(self, key_name: str, default: str = None) -> Optional[str] # Get a 'environment` variable from the user record or if that fails the server env.

# Get access to an in memory cache for the user, tools should use this instead of maintaining state themselves. 
def tool_memcache(self, tool_name: str) -> Dict[str, Any]

# Get access to a tool specific dict that is persisted with the user record
def tool_config(self, tool_name: str) -> Dict[str, Any]

# Get the list of workspaces for the user see: `//core/src/src/agent_c_core/src/agent_c/tools/base_workspace.py`
workspace_list: List['BaseWorkspace']

# Get the workspaces for a user, indexed by workspace name:
workspaces: Dict[str, 'BaseWorkspace']
```
