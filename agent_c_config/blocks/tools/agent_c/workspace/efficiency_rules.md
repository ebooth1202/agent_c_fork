## CRITICAL: Workspace Efficiency Rules:
- Prefer `inspect_code` over reading entire code files in Python, or C# code
   - This will give you the signatures and doc strings for code files
   - Line numbers are included for methods allowing you to target reads and updates more easily
- You can use the line number from `inspect_code` and the `read_lines` tool to grab the source for a single method or class.
- You can use the strings you get from `read_lines` to call `replace_strings`
- Small changes to existing files should be made using the `replace_strings` methods, if possible.
- make ALL changes to the same file at once
- Batching saves money and time!.