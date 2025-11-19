# TOOL-042: AceProtoTools

**Category**: Tools  
**Type**: Toolset

## Overview

Structured code analysis tools for exploring codebases, extracting entities, and understanding code structure without reading entire files. AceProtoTools provides targeted code inspection capabilities optimized for reconnaissance and entity discovery.

## Quick Navigation

Jump to specific tools:
- [explore_code_file](#explore-code-file)
- [get_code_summary](#get-code-summary)
- [get_public_interface](#get-public-interface)
- [get_entity_from_file](#get-entity-from-file)
- [get_entity_source](#get-entity-source)
- [get_entity_signature](#get-entity-signature)
- [get_entity_documentation](#get-entity-documentation)

## Core Capabilities

- **File Exploration**: Get code overview without full read
- **Entity Extraction**: Find classes, functions, and interfaces
- **Signature Inspection**: View method signatures and parameters
- **Documentation Retrieval**: Extract docstrings and comments
- **Public Interface Analysis**: Identify publicly exposed APIs
- **Source Retrieval**: Get specific entity source code

## Why Use AceProtoTools?

### Traditional Approach
```python
# Read entire file
content = workspace_read(path="//project/src/Controller.py")
# Parse manually to find classes
# Extract method signatures manually
# Read all code even if only need one method
```

### AceProtoTools Approach
```python
# Get code summary
summary = get_code_summary(path="//project/src/Controller.py")
# Returns: List of classes, functions, imports

# Get specific entity
entity = get_entity_from_file(
    path="//project/src/Controller.py",
    entity_name="UserController"
)
# Returns: Just the UserController class details
```

## When to Use This Suite

**✅ Good For:**
- Code reconnaissance and discovery
- Finding specific classes or functions
- Understanding code structure quickly
- Extracting entities for analysis
- API surface area identification
- Targeted code inspection

**❌ Not Ideal For:**
- Understanding full implementation logic
- Detailed code review (use **TOOL-001: workspace_read**)
- Execution flow analysis
- Non-code files

## Available Functions

| ID | Function | Purpose | When to Use |
|----|----------|---------|-------------|
| **TOOL-043** | explore_code_file | Get comprehensive file analysis | Initial reconnaissance |
| **TOOL-044** | get_code_summary | Get high-level file overview | Quick structure check |
| **TOOL-045** | get_public_interface | Identify public APIs | API analysis |
| **TOOL-046** | get_entity_from_file | Extract specific entity | Targeted extraction |
| **TOOL-047** | get_entity_source | Get entity source code | Detailed entity review |
| **TOOL-048** | get_entity_signature | Get method/function signature | Parameter inspection |
| **TOOL-049** | get_entity_documentation | Extract docstrings | Documentation review |

## Common Workflows

### Workflow 1: Code Reconnaissance
```python
# Step 1: Get file structure overview
summary = get_code_summary(path="//project/src/service.py")
# Returns: List of classes and functions

# Step 2: Explore specific class
entity = get_entity_from_file(
    path="//project/src/service.py",
    entity_name="PaymentService"
)

# Step 3: Get method signatures
for method in entity['methods']:
    sig = get_entity_signature(
        path="//project/src/service.py",
        entity_name=f"PaymentService.{method}"
    )
```

### Workflow 2: API Discovery
```python
# Find public interfaces
public_api = get_public_interface(path="//project/src/api.py")

# For each public method, get details
for item in public_api:
    doc = get_entity_documentation(
        path="//project/src/api.py",
        entity_name=item['name']
    )
```

### Workflow 3: Targeted Analysis
```python
# Find specific entity across files
files = workspace_grep(paths=["//project/**/*.py"], pattern="class UserManager")

# Extract entity from found file
entity = get_entity_from_file(
    path=files[0]['path'],
    entity_name="UserManager"
)

# Get source code
source = get_entity_source(
    path=files[0]['path'],
    entity_name="UserManager"
)
```

## Tool Efficiency

AceProtoTools is designed for efficiency:

```python
# Instead of reading full file (1000 lines)
full_content = workspace_read(path="//project/large_file.py")

# Just get what you need (10 lines)
entity = get_entity_from_file(
    path="//project/large_file.py",
    entity_name="SpecificClass"
)
```

## Supported Languages

Specific language support may vary. Check tool documentation for:
- Python
- JavaScript/TypeScript
- Java
- C#
- And others

## Comparison with Other Tools

| Need | Use This | Not This |
|------|----------|----------|
| **Find classes** | AceProtoTools | Read full file |
| **Extract method** | AceProtoTools | Read full file |
| **API discovery** | AceProtoTools | Manual parsing |
| **Full logic understanding** | workspace_read | AceProtoTools |
| **File search** | workspace_grep | AceProtoTools |

## Best Practices

### 1. Use Summary Before Detail
```python
# Start with overview
summary = get_code_summary(path="//project/file.py")

# Then explore specific entities
for class_name in summary['classes']:
    entity = get_entity_from_file(path="//project/file.py", entity_name=class_name)
```

### 2. Combine with workspace_grep
```python
# Find files containing pattern
files = workspace_grep(pattern="class.*Controller")

# Explore found files
for file_info in files:
    summary = get_code_summary(path=file_info['path'])
```

### 3. Target Specific Entities
```python
# Don't read full file if you just need one class
entity = get_entity_from_file(
    path="//project/module.py",
    entity_name="TargetClass"
)
```

## Integration with Knowledge Graphs

```python
# Extract entities using AceProtoTools
summary = get_code_summary(path="//project/service.py")

# Add to knowledge graph
for class_name in summary['classes']:
    create_entities(entities=[
        {"name": class_name, "type": "class"}
    ])
```

## Common Use Cases

### Use Case 1: API Documentation
```python
# Find all public methods
public = get_public_interface(path="//project/api.py")

# Generate documentation
docs = []
for item in public:
    sig = get_entity_signature(path="//project/api.py", entity_name=item['name'])
    doc = get_entity_documentation(path="//project/api.py", entity_name=item['name'])
    docs.append({"signature": sig, "documentation": doc})
```

### Use Case 2: Dependency Analysis
```python
# Get class details
entity = get_entity_from_file(
    path="//project/controller.py",
    entity_name="UserController"
)

# Analyze imports and dependencies
imports = entity.get('imports', [])
methods = entity.get('methods', [])
```

### Use Case 3: Code Metrics
```python
summary = get_code_summary(path="//project/module.py")

metrics = {
    "class_count": len(summary.get('classes', [])),
    "function_count": len(summary.get('functions', [])),
    "import_count": len(summary.get('imports', []))
}
```

## Related Tools

- **TOOL-001: WorkspaceTools** - For reading full files
- **TOOL-018: WorkspaceKnowledgeTools** - For storing discovered entities
- **TOOL-050: ReverseEngineeringTools** - For deeper analysis

---

## explore_code_file {#explore-code-file}

**ID**: TOOL-043

## Function Name

`explore_code_file`

## Purpose

Performs comprehensive analysis of a code file, returning detailed information about its structure, entities, and organization.

## Usage

```python
explore_code_file(
    path="//workspace/src/controller.py"
)
```

## When to Use

**✅ Use When:**
- Initial reconnaissance of code file
- Need comprehensive file analysis
- Want all available information

**❌ Not Ideal When:**
- Just need quick overview (use **TOOL-044: get_code_summary**)
- Looking for specific entity (use **TOOL-046: get_entity_from_file**)

## Output

Returns comprehensive analysis including:
- Classes and their methods
- Functions
- Imports
- Structure information

## Example

```python
analysis = explore_code_file(
    path="//project/src/service.py"
)

# Review findings
print(f"Classes: {analysis['classes']}")
print(f"Functions: {analysis['functions']}")
```

## Related Functions

- **TOOL-044: get_code_summary** - Lighter alternative
- **TOOL-046: get_entity_from_file** - For specific entities

---

## get_code_summary {#get-code-summary}

**ID**: TOOL-044

## Function Name

`get_code_summary`

## Purpose

Returns a high-level summary of a code file's structure without deep analysis.

## Usage

```python
summary = get_code_summary(
    path="//workspace/src/module.py"
)
```

## When to Use

**✅ Use When:**
- Quick structure overview needed
- Want list of classes and functions
- Initial reconnaissance
- Fast file assessment

**❌ Not Ideal When:**
- Need detailed entity information (use **TOOL-043: explore_code_file**)
- Want specific entity source (use **TOOL-047: get_entity_source**)

## Output

Returns lightweight summary:
- List of class names
- List of function names
- Import statements

## Example

```python
summary = get_code_summary(
    path="//project/src/api.py"
)

classes = summary.get('classes', [])
functions = summary.get('functions', [])

print(f"Found {len(classes)} classes and {len(functions)} functions")
```

## Best Practice

Use this before more expensive operations:

```python
# 1. Get summary
summary = get_code_summary(path="//project/file.py")

# 2. Decide what to explore further
if "UserController" in summary['classes']:
    entity = get_entity_from_file(
        path="//project/file.py",
        entity_name="UserController"
    )
```

## Related Functions

- **TOOL-043: explore_code_file** - More comprehensive analysis
- **TOOL-046: get_entity_from_file** - Get specific entities found in summary

---

## get_public_interface {#get-public-interface}

**ID**: TOOL-045

## Function Name

`get_public_interface`

## Purpose

Identifies publicly exposed APIs, methods, and classes in a code file, filtering out internal/private elements.

## Usage

```python
public_api = get_public_interface(
    path="//workspace/src/api.py"
)
```

## When to Use

**✅ Use When:**
- Analyzing API surface area
- Documenting public methods
- Understanding exposed functionality
- API versioning analysis

**❌ Not Ideal When:**
- Need all entities including private (use **TOOL-044: get_code_summary**)
- Want implementation details

## Output

Returns list of public entities:
- Public classes
- Public functions
- Public methods (non-private)

## Example

```python
public = get_public_interface(
    path="//project/src/service.py"
)

print("Public API:")
for item in public:
    print(f"- {item['name']} ({item['type']})")
```

## Common Workflow

```python
# 1. Get public interface
public = get_public_interface(path="//project/api.py")

# 2. Generate API documentation
for item in public:
    sig = get_entity_signature(path="//project/api.py", entity_name=item['name'])
    doc = get_entity_documentation(path="//project/api.py", entity_name=item['name'])
    
    print(f"## {item['name']}")
    print(f"Signature: {sig}")
    print(f"Documentation: {doc}")
```

## Related Functions

- **TOOL-048: get_entity_signature** - Get signatures of public methods
- **TOOL-049: get_entity_documentation** - Get docs for public methods

---

## get_entity_from_file {#get-entity-from-file}

**ID**: TOOL-046

## Function Name

`get_entity_from_file`

## Purpose

Extracts a specific entity (class, function, etc.) from a code file by name, returning its details without reading the entire file.

## Usage

```python
entity = get_entity_from_file(
    path="//workspace/src/controller.py",
    entity_name="UserController"
)
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| path | string | Yes | Path to code file |
| entity_name | string | Yes | Name of entity to extract |

## When to Use

**✅ Use When:**
- Know entity name, need details
- Targeted entity extraction
- Want just one class/function from large file

**❌ Not Ideal When:**
- Don't know entity name (use **TOOL-044: get_code_summary** first)
- Need source code (use **TOOL-047: get_entity_source**)

## Output

Returns entity details:
- Entity name and type
- Methods (for classes)
- Parameters
- Attributes
- Other metadata

## Examples

### Example 1: Extract Class
```python
entity = get_entity_from_file(
    path="//project/src/service.py",
    entity_name="PaymentService"
)

methods = entity.get('methods', [])
print(f"PaymentService has {len(methods)} methods:")
for method in methods:
    print(f"- {method}")
```

### Example 2: After Summary
```python
# First, get file overview
summary = get_code_summary(path="//project/file.py")

# Then extract specific class
for class_name in summary['classes']:
    if "Controller" in class_name:
        entity = get_entity_from_file(
            path="//project/file.py",
            entity_name=class_name
        )
        # Analyze entity
```

## Best Practice

Use this instead of reading full file when you only need one entity:

```python
# ❌ Inefficient
full_content = workspace_read(path="//project/large_file.py")
# Parse to find one class...

# ✅ Efficient
entity = get_entity_from_file(
    path="//project/large_file.py",
    entity_name="TargetClass"
)
```

## Related Functions

- **TOOL-044: get_code_summary** - Find entity names first
- **TOOL-047: get_entity_source** - Get entity source code
- **TOOL-048: get_entity_signature** - Get entity signature

---

## get_entity_source {#get-entity-source}

**ID**: TOOL-047

## Function Name

`get_entity_source`

## Purpose

Retrieves the complete source code of a specific entity (class, function, method) from a file.

## Usage

```python
source = get_entity_source(
    path="//workspace/src/service.py",
    entity_name="PaymentService"
)
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| path | string | Yes | Path to code file |
| entity_name | string | Yes | Name of entity |

## When to Use

**✅ Use When:**
- Need actual source code of entity
- Want to analyze implementation
- Extracting code for documentation
- Understanding specific class/function logic

**❌ Not Ideal When:**
- Just need signature (use **TOOL-048: get_entity_signature**)
- Just need structure (use **TOOL-046: get_entity_from_file**)
- Need whole file (use **TOOL-003: workspace_read**)

## Output

Returns complete source code of the specified entity as a string.

## Examples

### Example 1: Extract Class Source
```python
source = get_entity_source(
    path="//project/src/controller.py",
    entity_name="UserController"
)

# Analyze implementation
if "password" in source.lower():
    print("Contains password handling")
```

### Example 2: Extract Specific Method
```python
source = get_entity_source(
    path="//project/src/service.py",
    entity_name="PaymentService.process_payment"
)

# Review method implementation
```

### Example 3: Generate Documentation
```python
# Get entity list
summary = get_code_summary(path="//project/api.py")

# Extract source for each public entity
for class_name in summary['classes']:
    source = get_entity_source(
        path="//project/api.py",
        entity_name=class_name
    )
    
    # Add to documentation
    doc += f"## {class_name}\n\n```python\n{source}\n```\n\n"
```

## Method Extraction

For class methods, use dot notation:

```python
# Extract entire class
class_source = get_entity_source(entity_name="MyClass")

# Extract specific method
method_source = get_entity_source(entity_name="MyClass.my_method")
```

## Efficiency Note

More efficient than reading entire file when you only need one entity:

```python
# Instead of:
full_file = workspace_read(path="//project/large_file.py")
# Then manually finding the class...

# Use:
entity_source = get_entity_source(
    path="//project/large_file.py",
    entity_name="SpecificClass"
)
```

## Related Functions

- **TOOL-046: get_entity_from_file** - Get entity structure without source
- **TOOL-048: get_entity_signature** - Get just signature
- **TOOL-003: workspace_read** - Read entire file

---

## get_entity_signature {#get-entity-signature}

**ID**: TOOL-048

## Function Name

`get_entity_signature`

## Purpose

Retrieves the signature (parameters, return type) of a function, method, or class constructor without full implementation.

## Usage

```python
signature = get_entity_signature(
    path="//workspace/src/service.py",
    entity_name="process_payment"
)
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| path | string | Yes | Path to code file |
| entity_name | string | Yes | Name of entity |

## When to Use

**✅ Use When:**
- Need to know parameters
- Understanding method interface
- Generating API documentation
- Checking function signatures

**❌ Not Ideal When:**
- Need implementation (use **TOOL-047: get_entity_source**)
- Need full entity structure (use **TOOL-046: get_entity_from_file**)

## Output

Returns signature string showing:
- Function/method name
- Parameters with types (if available)
- Return type (if available)

## Examples

### Example 1: Function Signature
```python
sig = get_entity_signature(
    path="//project/src/utils.py",
    entity_name="calculate_total"
)

print(f"Signature: {sig}")
# Output: "calculate_total(items: List, tax_rate: float) -> float"
```

### Example 2: Method Signature
```python
sig = get_entity_signature(
    path="//project/src/service.py",
    entity_name="PaymentService.process"
)

# Output: "process(self, amount: Decimal, currency: str) -> Transaction"
```

### Example 3: API Documentation
```python
public = get_public_interface(path="//project/api.py")

print("API Reference:")
for item in public:
    sig = get_entity_signature(
        path="//project/api.py",
        entity_name=item['name']
    )
    print(f"- {sig}")
```

## Class Constructors

```python
# Get __init__ signature
sig = get_entity_signature(
    path="//project/src/model.py",
    entity_name="User.__init__"
)
```

## Lightweight Alternative

More efficient than getting full source when you only need the signature:

```python
# Lightweight
sig = get_entity_signature(entity_name="function")

# Heavier (unnecessary if only need signature)
source = get_entity_source(entity_name="function")
```

## Related Functions

- **TOOL-049: get_entity_documentation** - Get function documentation
- **TOOL-047: get_entity_source** - Get complete source
- **TOOL-045: get_public_interface** - Find public methods to inspect

---

## get_entity_documentation {#get-entity-documentation}

**ID**: TOOL-049

## Function Name

`get_entity_documentation`

## Purpose

Extracts docstrings and documentation comments for a specific entity (class, function, method).

## Usage

```python
docs = get_entity_documentation(
    path="//workspace/src/service.py",
    entity_name="PaymentService"
)
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| path | string | Yes | Path to code file |
| entity_name | string | Yes | Name of entity |

## When to Use

**✅ Use When:**
- Need entity documentation
- Generating API docs
- Understanding entity purpose
- Extracting docstrings

**❌ Not Ideal When:**
- Need implementation (use **TOOL-047: get_entity_source**)
- Need signature (use **TOOL-048: get_entity_signature**)

## Output

Returns documentation string containing:
- Docstring text
- Parameter descriptions
- Return value documentation
- Usage examples (if in docstring)

## Examples

### Example 1: Class Documentation
```python
docs = get_entity_documentation(
    path="//project/src/service.py",
    entity_name="PaymentService"
)

print(f"Documentation:\n{docs}")
```

### Example 2: Function Documentation
```python
docs = get_entity_documentation(
    path="//project/src/utils.py",
    entity_name="calculate_discount"
)

# Output: Function docstring with parameter and return descriptions
```

### Example 3: API Documentation Generation
```python
public = get_public_interface(path="//project/api.py")

api_docs = []
for item in public:
    sig = get_entity_signature(
        path="//project/api.py",
        entity_name=item['name']
    )
    docs = get_entity_documentation(
        path="//project/api.py",
        entity_name=item['name']
    )
    
    api_docs.append({
        "name": item['name'],
        "signature": sig,
        "documentation": docs
    })
```

## Method Documentation

For class methods:

```python
# Get class documentation
class_docs = get_entity_documentation(entity_name="MyClass")

# Get specific method documentation
method_docs = get_entity_documentation(entity_name="MyClass.my_method")
```

## Handling Missing Documentation

```python
docs = get_entity_documentation(entity_name="SomeClass")

if not docs or docs.strip() == "":
    print("No documentation available")
else:
    print(f"Documentation: {docs}")
```

## Common Workflow: Complete API Documentation

```python
# 1. Get public interface
public = get_public_interface(path="//project/api.py")

# 2. For each public entity, gather complete info
for item in public:
    name = item['name']
    
    # Get signature
    sig = get_entity_signature(path="//project/api.py", entity_name=name)
    
    # Get documentation
    docs = get_entity_documentation(path="//project/api.py", entity_name=name)
    
    # Generate documentation entry
    print(f"## {name}\n")
    print(f"**Signature:** `{sig}`\n")
    print(f"**Description:** {docs}\n")
```

## Related Functions

- **TOOL-048: get_entity_signature** - Get entity signature
- **TOOL-045: get_public_interface** - Find documented entities
- **TOOL-047: get_entity_source** - Get full source including comments
