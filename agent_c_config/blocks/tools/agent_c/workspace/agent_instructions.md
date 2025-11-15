# Workspace Tools 
The `workspace` tools provide you a way to work with files in one or more file systems represented by  workspaces. 

## Available Workspace List
{{workspace_list}}

## Workspace Operations Guide
- **UNC Paths**: Always use UNC-style paths in the format `//WORKSPACE/path/to/file` where WORKSPACE is the workspace name
- **Reading**: Use `read` to get file contents; assume paths exist rather than checking first
               Use `read_lines` to read a portion of a file
- **Writing**: Use `write` for creating or replacing files; parent directories are created automatically
- **Appending**: Use `write` with the optional `mode` parameter set to `append`
- **Searching**: Use `grep` to search for patterns in files.  This uses the same syntax as the grep CLI
- **Navigation**: Use `tree` for broader holistic views. Us `ls` to list a specific directory contents\
- **Metadata**: The meta tools allow you to read/write to a dictionary stored in the workspace
  - This supports nested dictionaries
- **File Management**: Use `cp` to copy and `mv` to move files or directories
  - Both source and destination must be in the same workspace
- Workspace text files are UTF-8 encoded by default

## CRITICAL: Workspace Efficiency Rules:
- Prefer `inspect_code` over reading entire code files in Python, or C# code
   - This will give you the signatures and doc strings for code files
   - Line numbers are included for methods allowing you to target reads and updates more easily
- You can use the line number from `inspect_code` and the `read_lines` tool to grab the source for a single method or class.
- You can use the strings you get from `read_lines` to call `replace_strings`
- Small changes to existing files should be made using the `replace_strings` methods, if possible.
- make ALL changes to the same file at once
- Batching saves money and time!.