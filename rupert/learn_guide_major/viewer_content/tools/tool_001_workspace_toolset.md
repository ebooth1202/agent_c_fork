# TOOL-001: WorkspaceTools

**Category**: Tools  
**Type**: Toolset

## Overview

Core workspace manipulation capabilities for reading, writing, and navigating files and directories in Agent C workspaces. These tools provide the foundational file system operations that agents use to interact with workspace content.

## Quick Navigation

Jump to specific tools:
- [workspace_tree](#workspace-tree)
- [workspace_read](#workspace-read)
- [workspace_write](#workspace-write)
- [workspace_ls](#workspace-ls)
- [workspace_grep](#workspace-grep)
- [workspace_mv](#workspace-mv)
- [workspace_cp](#workspace-cp)

## Available Functions

This tool suite provides:

- **workspace_tree** - Generate visual directory structure
- **workspace_read** - Read file contents
- **workspace_write** - Write or append to files
- **workspace_ls** - List directory contents
- **workspace_grep** - Search for patterns across files
- **workspace_mv** - Move or rename files
- **workspace_cp** - Copy files

## When to Use This Tool Suite

Use WorkspaceTools when you need to interact with workspace files and directories:

**✅ Good For:**
- Reading and analyzing file contents
- Creating and modifying files
- Navigating directory structures
- Searching for content patterns
- Organizing and managing workspace files

**❌ Not Ideal For:**
- Complex data storage (use **WorkspaceMetadataTools**)
- Structured knowledge management (use **WorkspaceKnowledgeTools**)
- Task organization (use **WorkspacePlanningTools**)

## Common Workflows

### Workflow 1: Reconnaissance
```
Step 1: Use workspace_tree to see overall structure
Step 2: Plan analysis based on structure
Step 3: Delegate modules to clones
```

### Workflow 2: File Analysis
```
Step 1: Use workspace_tree for overview
Step 2: Use workspace_grep to find specific content
Step 3: Use workspace_read for detailed understanding
```

### Workflow 3: File Organization
```
Step 1: Use workspace_ls to inventory current files
Step 2: Use workspace_mv to organize
Step 3: Use workspace_cp for backups if needed
```

## Suite-Level Best Practices

- Always verify paths exist before operations
- Use tree for reconnaissance, then targeted reads
- Prefer grep for finding content, read for understanding
- Use UNC-style paths (//workspace/path) for all operations

## Related Tools

- **WorkspacePlanningTools** - For task organization
- **WorkspaceMetadataTools** - For runtime data storage

## Related Techniques

- **TECH-002: ASCII Tree Structures** - Visualizing workspace structure

---

## workspace_tree {#workspace-tree}

**Tool Type**: Workspace Function

## Function Name

`workspace_tree`

## Purpose

Generates visual directory structure automatically, providing a hierarchical view of folders and files within a workspace path.

## Usage

```python
workspace_tree(
    path="//workspace/repo",
    folder_depth=2,    # How deep into folders
    file_depth=1       # At what depth to show files
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| path | string | Yes | N/A | UNC-style path to starting directory |
| folder_depth | integer | No | varies | How many levels deep to show folders |
| file_depth | integer | No | varies | At what folder depth to show files |

## Output Example

```
//project/source-code/
├── modules/
│   ├── auth/
│   │   ├── controllers/
│   │   └── services/
│   └── api/
├── tests/
└── config/
```

## When to Use

**✅ Use This Function When:**
- Starting reconnaissance of a new codebase
- Need to document project structure
- Planning strategic analysis approach
- Orienting yourself in unfamiliar workspace

**❌ Don't Use This Function When:**
- Need detailed file contents (use **workspace_read**)
- Searching for specific patterns (use **workspace_grep**)
- Already know exact file locations

## Use Cases

### 1. Reconnaissance
```
Step 1: workspace_tree → See overall structure
Step 2: Plan analysis based on structure
Step 3: Delegate modules to clones
```

### 2. Documentation
```
"Here's what the codebase looks like..."
[Shows tree]
"I'll analyze the auth and api modules"
```

### 3. Strategic Planning
```
See: /Controllers, /Services, /Models
Plan: Analyze Services first (foundation), then Controllers
```

## Examples

### Example 1: Shallow Overview
```python
workspace_tree(
    path="//project/repo",
    folder_depth=1,
    file_depth=0
)
```
**Use Case:** Quick overview of top-level structure

### Example 2: Medium Detail
```python
workspace_tree(
    path="//project/repo",
    folder_depth=2,
    file_depth=1
)
```
**Use Case:** Balanced view of structure with some file visibility

### Example 3: Deep Dive
```python
workspace_tree(
    path="//project/repo",
    folder_depth=3,
    file_depth=3
)
```
**Use Case:** Detailed exploration of nested structures

## Best Practices

- Start with shallow depth to get overview
- Increase depth progressively as needed
- Use for planning before detailed analysis
- Document structure before delegating work to clones

## Common Pitfalls

- ❌ **Too deep initially**: Start shallow, then go deeper
- ✅ **Instead**: Begin with folder_depth=1 or 2

- ❌ **Ignoring output**: Generate tree then don't use it for planning
- ✅ **Instead**: Use tree to guide analysis strategy

## Related Functions

- **workspace_ls** - For listing specific directory contents
- **workspace_read** - For reading files found in tree

## Used By Techniques

- **TECH-002: ASCII Tree Structures** - Creating visual hierarchies

---

## workspace_read {#workspace-read}

**Tool Type**: Workspace Function

## Function Name

`workspace_read`

## Purpose

Reads the complete contents of a text file from the workspace using UNC-style paths.

## Usage

```python
workspace_read(
    path="//workspace/path/to/file.txt",
    encoding="utf-8",          # Optional
    max_tokens=25000           # Optional
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| path | string | Yes | N/A | UNC-style path to file |
| encoding | string | No | "utf-8" | File encoding |
| max_tokens | integer | No | 25000 | Maximum tokens to read |

## Output

Returns the complete text content of the file as a string.

## When to Use

**✅ Use This Function When:**
- Need to read entire file contents
- Analyzing code or configuration files
- Reading documentation or data files
- Understanding file structure

**❌ Don't Use This Function When:**
- File is extremely large (use `workspace_read_lines` for sections)
- Just need to find specific content (use **workspace_grep**)
- Only need file list (use **workspace_ls**)

## Examples

### Example 1: Basic File Read
```python
content = workspace_read(
    path="//project/src/config.yaml"
)
```

### Example 2: Reading with Custom Encoding
```python
content = workspace_read(
    path="//project/data/legacy.txt",
    encoding="latin-1"
)
```

## Best Practices

- Verify file exists before reading
- Use workspace_tree or workspace_ls to discover files first
- Consider file size before reading
- Use workspace_read_lines for large files

## Related Functions

- **workspace_tree** - Discover files before reading
- **workspace_grep** - Search without reading entire files
- **workspace_write** - Write content back to files

---

## workspace_write {#workspace-write}

**Tool Type**: Workspace Function

## Function Name

`workspace_write`

## Purpose

Writes or appends text data to files in the workspace using UNC-style paths.

## Usage

```python
workspace_write(
    path="//workspace/path/to/file.txt",
    data="Content to write",
    mode="write"  # or "append"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| path | string | Yes | N/A | UNC-style path to file |
| data | string | Yes | N/A | Text content to write |
| mode | string | No | "write" | "write" (overwrite) or "append" |

## When to Use

**✅ Use This Function When:**
- Creating new files
- Updating existing files
- Appending to log or data files
- Saving analysis results

**❌ Don't Use This Function When:**
- Need structured data storage (use **WorkspaceMetadataTools**)
- Need atomic operations across multiple values

## Examples

### Example 1: Create New File
```python
workspace_write(
    path="//project/.scratch/analysis.md",
    data="# Analysis Results\n\nFindings...",
    mode="write"
)
```

### Example 2: Append to Existing File
```python
workspace_write(
    path="//project/.scratch/log.txt",
    data="\n2024-01-15: Analysis complete",
    mode="append"
)
```

## Best Practices

- Use `.scratch/` for temporary working files
- Use descriptive filenames
- Check if file exists before overwriting important data
- Use append mode for logs and incremental data

## Related Functions

- **workspace_read** - Read file contents
- **workspace_mv** - Move/rename files
- **workspace_cp** - Copy files

---

## workspace_ls {#workspace-ls}

**Tool Type**: Workspace Function

## Function Name

`workspace_ls`

## Purpose

Lists the contents of a directory in the workspace, showing files and subdirectories.

## Usage

```python
workspace_ls(
    path="//workspace/directory",
    max_tokens=5000  # Optional
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| path | string | Yes | N/A | UNC-style path to directory |
| max_tokens | integer | No | 5000 | Maximum response size |

## When to Use

**✅ Use This Function When:**
- Need to list files in specific directory
- Inventorying directory contents
- Verifying file exists in location
- Quick directory check

**❌ Don't Use This Function When:**
- Need recursive directory structure (use **workspace_tree**)
- Need to read file contents (use **workspace_read**)
- Searching for patterns (use **workspace_grep**)

## Examples

### Example 1: List Directory
```python
workspace_ls(
    path="//project/src/controllers"
)
```

### Example 2: List Root
```python
workspace_ls(
    path="//project"
)
```

## Best Practices

- Use workspace_tree for overview first
- Use ls for targeted directory inspection
- Verify paths exist before operations

## Related Functions

- **workspace_tree** - Recursive directory structure
- **workspace_read** - Read discovered files

---

## workspace_grep {#workspace-grep}

**Tool Type**: Workspace Function

## Function Name

`workspace_grep`

## Purpose

Searches for text patterns across files in the workspace, similar to Unix `grep` command. Returns matching lines with line numbers and file paths.

## Usage

```python
workspace_grep(
    paths=["//workspace/src/**/*.py"],  # Can use wildcards
    pattern="class.*Controller",        # Regex pattern
    ignore_case=True,                    # Optional
    recursive=True,                      # Optional
    max_tokens=10000                     # Optional
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| paths | list | Yes | N/A | UNC-style paths with wildcards |
| pattern | string | Yes | N/A | Regex pattern to search |
| ignore_case | boolean | No | False | Case-insensitive search |
| recursive | boolean | No | False | Search subdirectories |
| max_tokens | integer | No | 10000 | Maximum response size |

## When to Use

**✅ Use This Function When:**
- Searching for specific patterns across multiple files
- Finding all occurrences of a class, method, or variable
- Locating configuration values
- Discovering file locations based on content

**❌ Don't Use This Function When:**
- Need full file contents (use **workspace_read**)
- Just listing files (use **workspace_ls**)
- Need structured code analysis (use **AceProtoTools**)

## Examples

### Example 1: Find Class Definitions
```python
workspace_grep(
    paths=["//project/src/**/*.py"],
    pattern="^class ",
    recursive=True
)
```

### Example 2: Find Configuration Keys
```python
workspace_grep(
    paths=["//project/**/*.yaml"],
    pattern="api_key",
    ignore_case=True,
    recursive=True
)
```

## Best Practices

- Use specific patterns to reduce false matches
- Use wildcards in paths for broader search
- Enable ignore_case for configuration searches
- Use grep to FIND, then read to UNDERSTAND

## Common Workflow

```
Step 1: Use workspace_grep to find relevant files
Step 2: Use workspace_read to analyze found files
Step 3: Use workspace_tree for context
```

## Related Functions

- **workspace_read** - Read files found by grep
- **workspace_tree** - Overview before searching
- **AceProtoTools** - Structured code analysis

---

## workspace_mv {#workspace-mv}

**Tool Type**: Workspace Function

## Function Name

`workspace_mv`

## Purpose

Moves or renames files and directories within the workspace using UNC-style paths.

## Usage

```python
workspace_mv(
    src_path="//workspace/old/location/file.txt",
    dest_path="//workspace/new/location/file.txt"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| src_path | string | Yes | N/A | Source UNC-style path |
| dest_path | string | Yes | N/A | Destination UNC-style path |

## When to Use

**✅ Use This Function When:**
- Reorganizing workspace files
- Renaming files for clarity
- Moving files to trash (.scratch/trash)
- Cleaning up temporary files

**❌ Don't Use This Function When:**
- Need to keep original (use **workspace_cp**)
- Moving between different workspaces
- Need to preserve multiple versions

## Examples

### Example 1: Rename File
```python
workspace_mv(
    src_path="//project/temp_analysis.md",
    dest_path="//project/final_analysis.md"
)
```

### Example 2: Move to Trash
```python
workspace_mv(
    src_path="//project/outdated_file.txt",
    dest_path="//project/.scratch/trash/outdated_file.txt"
)
```

## Best Practices

- Move obsolete files to .scratch/trash instead of deleting
- Verify destination directory exists
- Use descriptive new names when renaming
- Organize by moving to appropriate subdirectories

## Workspace Conventions

- **Trash**: Move to `//workspace/.scratch/trash/`
- **Temp**: Keep working files in `//workspace/.scratch/`
- **Final**: Move completed work to appropriate permanent locations

## Related Functions

- **workspace_cp** - Copy instead of move
- **workspace_ls** - List files to organize

---

## workspace_cp {#workspace-cp}

**Tool Type**: Workspace Function

## Function Name

`workspace_cp`

## Purpose

Copies files or directories within the workspace using UNC-style paths, preserving the original.

## Usage

```python
workspace_cp(
    src_path="//workspace/source/file.txt",
    dest_path="//workspace/destination/file.txt"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| src_path | string | Yes | N/A | Source UNC-style path |
| dest_path | string | Yes | N/A | Destination UNC-style path |

## When to Use

**✅ Use This Function When:**
- Creating backups before modifications
- Duplicating files for experimentation
- Copying templates for reuse
- Preserving original while creating variant

**❌ Don't Use This Function When:**
- Don't need to preserve original (use **workspace_mv**)
- Creating many backups (consider version control)
- Large file operations (consider alternatives)

## Examples

### Example 1: Create Backup
```python
workspace_cp(
    src_path="//project/important_config.yaml",
    dest_path="//project/.scratch/backup/config_backup.yaml"
)
```

### Example 2: Copy Template
```python
workspace_cp(
    src_path="//project/templates/analysis_template.md",
    dest_path="//project/.scratch/new_analysis.md"
)
```

## Best Practices

- Store backups in `.scratch/backup/` directory
- Use descriptive names for copies
- Consider if backup is truly needed
- Clean up old backups periodically

## Common Workflow

```
Step 1: Create backup with workspace_cp
Step 2: Modify original with workspace_write
Step 3: If successful, optionally remove backup
```

## Related Functions

- **workspace_mv** - Move instead of copy
- **workspace_write** - Modify copied files
