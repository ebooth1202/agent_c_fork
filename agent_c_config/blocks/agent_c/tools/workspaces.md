## Workspaces (`//core/src/agent_c/tools/base_workspace.py`)

The workspace object provides access to file systems, both local and remote. It has the following methods:

```python
async def path_exists(self, file_path: str) -> bool
async def tree(self, relative_path: str, folder_depth: int, file_depth: int) -> str
async def walk(self, start_path: str, extensions: List[str] = None) -> Tuple[Optional[str], List[str]]
async def read_bytes_internal(self, file_path: str) -> bytes
async def read_bytes_base64(self, file_path: str) -> str
async def write_bytes(self, file_path: str, mode: str, data: bytes) -> str
def full_path(self, path: str, mkdirs: bool = True) -> Optional[str]
async def ls(self, path: str) -> str
async def read(self, path: str) -> str
async def read_internal(self, file_path: str, encoding: Optional[str] = "utf-8") -> Optional[str]
async def write(self, path: str, mode: str, data: str) -> str
async def cp(self, src_path: str, dest_path: str) -> str:
async def mv(self, src_path: str, dest_path: str) -> str
async def is_directory(self, path: str) -> bool
# read/write metadata ising dot notation
def metadata(self, key: str, include_hidden: bool = False) -> Any
def metadata_write(self, key: str, value: Any) -> Any:
```

### Workspace paths
- Workspace paths are expressed UNC style `//[workspace name]/path/to/file` for a full path.
  - Paths without the leading workspace name are considered within the currently active workspace for the chat session 
- The `WorkspacePath`, from `base_workspace.py` makes it easy for tools to gain access to a workspace for a user:

```python
ws_path = WorkspacePath(path, context)
if ws_path.error_message is not None:
    return ws_path.error_message

# If error_message is not none, the workspace exists.
workspace_name: str = ws_path.source
workspace: 'BaseWorkspace' = ws_path.workspace
relative_path: str = ws_path.path
path_on_disk: str = ws_path.os_path
```