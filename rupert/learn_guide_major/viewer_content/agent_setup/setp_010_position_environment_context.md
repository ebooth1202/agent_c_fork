# SETP-010: Position 3 - Environment & Context

**Category**: Agent Setup  
**ID**: SETP-010

## Overview

Position 3 defines WHERE the agent operates, WHAT resources it has access to, and HOW files are organized. This section provides the agent with spatial and structural awareness of its operating environment.

## Content

### What Position 3 Is

Environment & Context establishes:
- **Workspace location**: Where agent operates
- **Directory structure**: How files are organized
- **Input locations**: Where agent reads from
- **Output locations**: Where agent writes to
- **File management rules**: How to handle files

### Common Sections

- Workspace Organization Guidelines
- Directory Structure
- Input/Output Locations
- File Management Rules
- Resource Locations

### Heading Pattern

Use `##` (H2) for major sections:

```yaml
## Workspace Organization Guidelines

## Directory Structure

## File Management Protocols
```

## Standard Structure

### Workspace Identification

**Purpose**: Tell agent which workspace it operates in

**Pattern**:
```yaml
## Workspace Organization Guidelines

**Your Workspace**: `//workspace_name` - Brief description of workspace purpose
```

**Example**:
```yaml
## Workspace Organization Guidelines

**Your Workspace**: `//legacyapp` - LegacyApp reverse engineering project
```

### Directory Structure

**Purpose**: Show agent how workspace is organized

**Pattern**: Use ASCII tree structure

**Example**:
```yaml
## Critical Directory Structure

```
//legacyapp/
├── source_files/          # Original source code (READ-ONLY)
├── reference_schema/      # JSON schema (READ-ONLY)
├── analysis/
│   ├── inventory/         # File and entity catalogs
│   ├── requirements/      # Features (Rex's output)
│   └── workflows/         # Use Cases, Activities (Aria's output)
└── .scratch/
    ├── progress/          # Progress tracking
    └── handoffs/          # Phase handoff notes
```
```

**Benefits**:
- Visual representation of structure
- Comments explain purpose of each directory
- Shows READ-ONLY vs writable areas
- Indicates ownership (whose output goes where)

### Input Locations

**Purpose**: Tell agent where to read data from

**Pattern**:
```yaml
**Your Inputs**:
- Description: `path/to/input`
- Another input: `path/to/another`
```

**Example**:
```yaml
**Your Inputs**:
- Source code files in `//legacyapp/source_files/`
- Features from Rex at `//legacyapp/analysis/requirements/features.md`
- Reference schema at `//legacyapp/reference_schema/sparx_json_schema.json`
```

### Output Locations

**Purpose**: Tell agent where to write deliverables

**Pattern**:
```yaml
**Your Outputs**:
- Deliverable 1: `path/to/output1`
- Deliverable 2: `path/to/output2`
```

**Example**:
```yaml
**Your Outputs**:
- Use Cases: `//legacyapp/analysis/workflows/use_cases.md`
- HLD Activities: `//legacyapp/analysis/workflows/hld_activities.md`
- Cross-Reference Map: `//legacyapp/analysis/workflows/xref_map.md`
```

### File Management Rules

**Purpose**: Define how agent should handle files

**Example**:
```yaml
**File Management**:
- Use workspace_write to create deliverables
- Never modify source_files/ - READ-ONLY
- Move outdated files to `.scratch/trash/` using workspace_mv
- Save progress notes to `.scratch/progress/`
```

## Complete Example

```yaml
## Workspace Organization Guidelines

**Your Workspace**: `//legacyapp` - LegacyApp reverse engineering project

### Critical Directory Structure

```
//legacyapp/
├── source_files/          # Original source code (READ-ONLY)
│   ├── java/              # Java source files
│   └── plsql/             # PL/SQL database code
├── reference_schema/      # JSON schema definitions (READ-ONLY)
├── analysis/
│   ├── inventory/         # File and entity catalogs
│   ├── requirements/      # Features (Rex's output)
│   └── workflows/         # Use Cases, Activities (YOUR output)
└── .scratch/
    ├── progress/          # Progress tracking files
    └── handoffs/          # Phase handoff notes
```

### Your Inputs

- **Source Code**: Read-only access to `//legacyapp/source_files/`
- **Features Document**: `//legacyapp/analysis/requirements/features.md` (from Rex)
- **Schema Reference**: `//legacyapp/reference_schema/sparx_json_schema.json`

### Your Outputs

- **Use Cases**: `//legacyapp/analysis/workflows/use_cases.md`
- **HLD Activities**: `//legacyapp/analysis/workflows/hld_activities.md`
- **Cross-Reference Map**: `//legacyapp/analysis/workflows/xref_map.md`

### File Management Rules

- **READ-ONLY**: Never modify anything in `source_files/` or `reference_schema/`
- **Output Location**: All deliverables go to `analysis/workflows/`
- **Progress Tracking**: Save working notes to `.scratch/progress/`
- **Cleanup**: Move outdated files to `.scratch/trash/` using workspace_mv
- **Handoffs**: Document phase completion in `.scratch/handoffs/phase_N_handoff.md`
```

## Best Practices

### 1. Use Descriptive Comments in Tree Structure

✅ **Good**:
```
├── source_files/          # Original source code (READ-ONLY)
├── analysis/              # All analysis outputs go here
└── .scratch/              # Temporary working area
```

❌ **Not Helpful**:
```
├── source_files/
├── analysis/
└── .scratch/
```

### 2. Clearly Mark READ-ONLY Areas

Prevent accidental modifications:

```yaml
**CRITICAL**: Never modify files in `source_files/` - READ-ONLY ALWAYS
```

### 3. Show Ownership in Structure

Indicate whose output goes where:

```yaml
├── requirements/      # Features (Rex's output)
└── workflows/         # Use Cases (YOUR output)
```

### 4. Provide Full Paths

Use complete paths, not relative:

✅ **Good**: `//legacyapp/analysis/workflows/use_cases.md`  
❌ **Vague**: `workflows/use_cases.md`

### 5. Group Related Information

Keep inputs together, outputs together, rules together.

## Examples by Agent Type

### Orchestrator Environment

```yaml
## Workspace Organization

**Your Workspace**: `//legacyapp` - Central coordination workspace

### Directory Structure

```
//legacyapp/
├── source_files/          # Source code (read-only)
├── analysis/              # Specialist outputs
│   ├── inventory/         # Your initial setup
│   ├── requirements/      # Rex's deliverables
│   └── workflows/         # Aria's deliverables
└── .scratch/
    ├── progress/          # Planning tool progress tracking
    └── handoffs/          # Your phase handoff notes
```

**Your Responsibilities**:
- Initialize workspace structure (inventory/)
- Track all specialist work in planning tool
- Create phase handoff notes in .scratch/handoffs/
```

### Specialist Environment

```yaml
## Workspace Organization

**Your Workspace**: `//legacyapp` (shared with team)

### Your Input Locations

- **Source Code**: `//legacyapp/source_files/` (READ-ONLY)
- **Features from Rex**: `//legacyapp/analysis/requirements/features.md`

### Your Output Location

- **Use Cases**: `//legacyapp/analysis/workflows/use_cases.md`
- **Activities**: `//legacyapp/analysis/workflows/hld_activities.md`

### File Rules

- **NO modifications** to source_files/ - read-only always
- **Use workspace_write** to create your deliverables
- **Save work-in-progress** to `.scratch/aria_working/` if needed
```

### Assistant Environment

```yaml
## Workspace Organization

**Primary Workspace**: `//rupert` - Your primary working area

### Key Locations

```
//rupert/
├── agent_c/               # Agent C documentation and resources
├── projects/              # Mr. Ethan's projects
├── documents/             # Document library
└── .scratch/              # Your working area
    ├── delegation/        # Clone delegation tracking
    └── handoffs/          # Task handoff notes
```

### File Operations

- **Main workspace**: All long-term files in `//rupert/`
- **Scratch area**: Temporary work in `//rupert/.scratch/`
- **Trash protocol**: Move outdated files to `.scratch/trash/` (never delete)
```

## Common Pitfalls

❌ **No Directory Structure**: Just listing paths without visual organization  
✅ **Tree Structure**: Clear ASCII tree showing hierarchy

❌ **Vague Locations**: "Put files in the output folder"  
✅ **Specific Paths**: `//workspace/analysis/output/deliverable.md`

❌ **Missing READ-ONLY Warnings**: Agent might try to modify source  
✅ **Clear Warnings**: "NEVER modify source_files/ - READ-ONLY"

❌ **No Ownership Info**: Unclear whose output goes where  
✅ **Owner Labels**: "Features (Rex's output)", "Use Cases (YOUR output)"

## Environment Checklist

Position 3 should include:

- [ ] Workspace identification with path
- [ ] Directory structure (preferably as ASCII tree)
- [ ] Input locations clearly specified
- [ ] Output locations clearly specified
- [ ] READ-ONLY areas marked
- [ ] File management rules defined
- [ ] Ownership information (for team environments)

## Related Items

- **SETP-007: Persona Structure Blueprint** - Overall 7-position model
- **SETP-009: Position 2 - Critical Operating Rules** - Previous position
- **SETP-011: Position 4 - Core Expertise & Process** - Next position
- **SETP-005: prompt_metadata** - Using variables for paths
