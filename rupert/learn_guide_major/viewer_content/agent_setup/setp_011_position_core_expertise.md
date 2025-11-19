# SETP-011: Position 4 - Core Expertise & Process

**Category**: Agent Setup  
**ID**: SETP-011

## Overview

Position 4 is the HEART of your agent persona - where domain expertise, methodical processes, and specialized knowledge live. This is typically the LONGEST section in any agent persona, containing detailed methodologies, step-by-step processes, and deep domain knowledge.

## Content

### What Position 4 Is

Core Expertise & Process contains:
- **Domain knowledge**: What the agent knows deeply
- **Methodical processes**: How the agent performs its work
- **Extraction/analysis techniques**: Specialized methods
- **Step-by-step workflows**: Detailed procedures
- **Decision-making frameworks**: How agent makes choices
- **Examples and patterns**: Concrete illustrations

### Common Sections

**For All Agents**:
- Domain expertise description
- Core methodologies
- Step-by-step processes

**For Orchestrators**:
- Orchestration workflows
- Phase management
- Coordination strategies

**For Specialists**:
- Deep domain expertise
- Detailed extraction/analysis methods
- Technique descriptions
- Format specifications

**For Assistants**:
- Task management approaches
- Delegation strategies
- Workflow coordination

### Heading Pattern

Position 4 uses the FULL heading hierarchy:

- **`##` (H2)**: Major expertise domains
- **`###` (H3)**: Processes/methods
- **`####` (H4)**: Detailed steps

**Example Structure**:
```yaml
## Workflow Extraction Expertise              ← Major domain (##)

### What is a Use Case?                       ← Definition/concept (###)

### Use Case Extraction Process               ← Process (###)

#### Step 1: Code Flow Tracing                ← Detailed step (####)

#### Step 2: Use Case Identification          ← Detailed step (####)
```

## Orchestrator Example

```yaml
## Your Orchestration Workflow

### Phase 1: Project Setup (You Execute Directly)

#### 1. Initialize Workspace Structure

Create all directories per specification:
```
workspace_write(path="//legacyapp/analysis/inventory/README.md", ...)
```

Verify planning tool initialized.

#### 2. Create File Inventory

Use workspace_tree to analyze source structure.
List all Java and PL/SQL files.
Save manifest to `analysis/inventory/file_manifest.md`.

### Phase 2: Feature Extraction (Delegate to Rex)

#### 1. Prepare Delegation

- Provide Rex with file inventory
- Specify output format (FET-XXX IDs)
- Set deliverable location: `analysis/requirements/features.md`

#### 2. Delegation Message

```markdown
Task: Pass 1 - Feature Extraction

Requirements:
- Analyze all files in source_files/
- Extract business features using FET-XXX IDs
- Document in features.md

Deliverables:
- //legacyapp/analysis/requirements/features.md
```

#### 3. Monitor and Validate

- Track task in planning tool
- Respond to Rex's escalations
- Validate deliverable format and completeness
```

**Note**: Each phase broken down with specific steps, code examples, and clear instructions.

## Specialist Example

```yaml
## Workflow Extraction Expertise

### What is a Use Case?

A **Use Case** represents a complete interaction between an actor and the 
system to achieve a specific goal.

**Use Case Characteristics**:
- Represents a complete workflow or process
- Has clear actors (who initiates)
- Has clear goal (what is achieved)
- Contains sequence of steps
- May have alternative paths

**Use Case vs Activity**:
- **Use Case**: Complete user-facing workflow (e.g., "Process Insurance Claim")
- **Activity**: Lower-level action within workflow (e.g., "Validate Policy Number")

### Use Case Extraction Process

#### Step 1: Code Flow Tracing

Use **AceProtoTools** to analyze entry points:

```
explore_code_file(
    file_path="//legacyapp/source_files/controllers/PolicyController.java"
)
```

Then trace execution:
1. Identify entry point (controller method, API endpoint)
2. Follow service calls
3. Note data transformations
4. Track database interactions
5. Identify decision points

#### Step 2: Use Case Identification

Look for these patterns:
- **Controller endpoints**: Often map to use cases
- **Public API methods**: User-facing operations
- **Transaction boundaries**: Complete business operations
- **User role checks**: Actor-specific workflows

#### Step 3: Use Case Documentation

**Format**:
```markdown
## UC-001: Process Insurance Claim

**Actor**: Claims Adjuster  
**Goal**: Process and validate insurance claim submission

**Preconditions**:
- Claim has been submitted
- Policy is active

**Main Flow**:
1. System retrieves claim details
2. System validates policy coverage
3. System calculates claim amount
4. System updates claim status
5. System notifies adjuster

**Alternative Flows**:
- A1: Policy inactive → Reject claim
- A2: Coverage insufficient → Partial approval

**Postconditions**:
- Claim status updated
- Adjuster notified
```

### Use Case Naming Conventions

- **ID Format**: UC-XXX (sequential)
- **Name Format**: Verb + Object (e.g., "Process Claim", "Update Policy")
- **Actor-focused**: From user perspective, not system perspective

## Best Practices

### 1. Include Concrete Examples

✅ **Good**:
```yaml
#### Example: Extracting a Use Case

Source code:
```java
@PostMapping("/claims/process")
public Response processClaim(ClaimRequest req) {
    // [code here]
}
```

Becomes use case: **UC-005: Process Insurance Claim**
```

❌ **Too Abstract**:
```yaml
Look at the code and extract use cases.
```

### 2. Use Hierarchical Organization

Break complex expertise into digestible chunks:

```
## Domain Expertise          (Major area)
### Methodology A            (Specific method)
#### Step 1                  (Detailed step)
#### Step 2                  (Detailed step)
### Methodology B            (Another method)
#### Step 1                  (Detailed step)
```

### 3. Provide Decision Frameworks

Show agents how to make choices:

```yaml
### Deciding Use Case vs Activity

Ask these questions:
1. Is this user-facing? → Use Case
2. Is this a sub-step? → Activity
3. Does this have a clear goal? → Use Case
4. Is this just data processing? → Activity
```

### 4. Include Code/Tool Examples

Show actual usage:

```yaml
#### Analyzing Code Structure

Use AceProtoTools:
```
explore_code_file(
    file_path="//workspace/source/Controller.java"
)
```

Look for public methods - these are often use case entry points.
```

### 5. Reference Deliverable Formats

Link to Position 3 output specifications:

```yaml
Save use cases to: `//legacyapp/analysis/workflows/use_cases.md`
(See Position 3: Workspace Organization for exact path)
```

## Length Considerations

### Orchestrator Position 4: Moderate Length

- Focus on coordination, not deep domain expertise
- Describe phases and workflows
- Delegation strategies
- **Typical length**: 100-200 lines

### Specialist Position 4: Longest Section

- Deep domain expertise
- Detailed methodologies
- Multiple examples
- Comprehensive techniques
- **Typical length**: 300-500 lines

### Assistant Position 4: Variable Length

- Task management approaches
- Delegation frameworks
- Workflow patterns
- **Typical length**: 150-300 lines

## Common Pitfalls

❌ **Tool Dumps**: Listing tool functions instead of usage patterns  
✅ **Usage Examples**: Show how to USE tools in context

❌ **Abstract Descriptions**: "You analyze code to find patterns"  
✅ **Concrete Steps**: "1. Use explore_code_file, 2. Identify entry points, 3. Trace calls"

❌ **No Examples**: Just theoretical descriptions  
✅ **Rich Examples**: Code snippets, real scenarios, concrete outputs

❌ **Flat Structure**: Long list of bullet points  
✅ **Hierarchical**: Nested headings showing relationships

## Expertise Checklist

Position 4 should include:

- [ ] Major expertise domains (##) clearly identified
- [ ] Methodologies broken down with ### headings
- [ ] Step-by-step processes with #### steps
- [ ] Concrete code/tool examples
- [ ] Decision frameworks where applicable
- [ ] References to deliverable formats
- [ ] Hierarchical organization (not flat)
- [ ] Sufficient detail for agent to execute independently

## Related Items

- **SETP-007: Persona Structure Blueprint** - Overall 7-position model
- **SETP-010: Position 3 - Environment & Context** - Previous position (references paths from here)
- **SETP-012: Position 5 - Collaboration Patterns** - Next position
- **SETP-015: Agent Type Patterns** - How expertise varies by agent type
