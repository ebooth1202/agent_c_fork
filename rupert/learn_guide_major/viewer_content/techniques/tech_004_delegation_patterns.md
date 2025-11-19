# TECH-004: Delegation Template Patterns

**Category**: Techniques  
**ID**: TECH-004

## Overview

Delegation Template Patterns provides a structured format for orchestrating agents to delegate work to specialist agents. Using this template ensures complete, clear instructions that specialists can execute confidently without back-and-forth clarification.

## When to Use This Technique

**✅ Use this template when:**
- Orchestrators delegating to specialists
- Complex analysis requiring clear structure
- Multi-phase workflows with dependencies
- Multiple specialists need to coordinate
- Quality gates and validation required
- Work needs to be resumable if interrupted

**❌ Don't use this template when:**
- Simple one-off questions ("What's the file count?")
- Quick consultations ("Review this design")
- Iterative conversations (use `ateam_chat` instead)
- No dependencies or coordination needed

## The Template Structure

```markdown
Task: [Phase name and objective]

Requirements:
- [Specific extraction or analysis requirements]
- [Output format expectations]
- [Source code locations to analyze]

Deliverables:
- [Expected markdown file paths]
- [Specific format requirements]

Context:
- [Prior phase outputs to reference]
- [Dependencies on other specialists]
```

## Tools & Resources Used

This technique is used when delegating via:

- **AgentCloneTools** - For delegating to clones of your own agent
  - **act_oneshot** - Quick one-time clone tasks
  - **act_chat** - Extended clone sessions
- **AgentTeamTools** - For collaborating with specialist agents
  - **ateam_oneshot** - Quick consultation with specialist
  - **ateam_chat** - Ongoing collaboration with specialist

## Step-by-Step Process

### Step 1: Define the Task (Phase and Objective)

**Objective**: Clearly identify what phase of work this is and the specific goal

**Format**:
```markdown
Task: [Phase name] - [Specific objective]
```

**Examples**:
- `Task: Pass 1 - Feature Extraction from Controllers`
- `Task: Pass 2 - Authentication & Authorization Pattern Analysis`
- `Task: Phase 3 - Integration Pattern Analysis and Modernization Recommendations`

**What to include:**
- **Phase name**: What phase of work is this? (Pass 1, Pass 2, Enhancement, etc.)
- **Objective**: What is the specific goal of this task?

**Why this matters**: Gives specialist immediate context about where this fits in the larger workflow.

---

### Step 2: Specify Requirements (What, How, Where)

**Objective**: Define exactly what needs to be analyzed, the expected format, and where to look

**Format**:
```markdown
Requirements:
- [Specific extraction or analysis requirements] (WHAT)
- [Output format expectations] (HOW)
- [Source code locations to analyze] (WHERE)
```

#### Requirement 1: What Needs to be Analyzed

**Examples**:
- "Extract all API endpoints and their HTTP methods"
- "Identify authentication and authorization patterns"
- "Map data flow between layers"
- "Document error handling approaches"

#### Requirement 2: Output Format

**Examples**:
- "Markdown tables with endpoint, method, parameters columns"
- "Bulleted lists grouped by functionality"
- "Structured sections: Public APIs, Internal APIs, Helper Methods"
- "Code snippets with explanatory commentary"

#### Requirement 3: Source Locations

**Examples**:
- `//workspace/BusinessApp/Controllers/**/*.vb`
- `//workspace/src/Services/Authentication/*.cs`
- `//workspace/Database/Migrations/*.sql`
- `//workspace/Tests/Integration/**/*.test.js`

**Best Practice**: Use glob patterns for flexibility and precision

---

### Step 3: Define Deliverables (Outputs and Format Details)

**Objective**: Specify exactly where outputs should be saved and formatting requirements

**Format**:
```markdown
Deliverables:
- [Expected markdown file paths]
- [Specific format requirements]
```

#### Deliverable 1: Output File Paths

**Examples**:
- `//workspace/.scratch/features/controller_features.md`
- `//workspace/.scratch/analyze_source/pass1/authentication_analysis.md`
- `//workspace/documentation/api_endpoints.md`

**Best Practice**: Use consistent directory structure (e.g., `.scratch/` for work outputs)

#### Deliverable 2: Format Requirements

**Examples**:
- "Use H2 for each controller, H3 for endpoints"
- "Include table of contents at top"
- "Add code block examples for complex logic"
- "Use consistent naming: ControllerName_MethodName"

---

### Step 4: Provide Context (Background and Dependencies)

**Objective**: Give specialist the bigger picture and coordination information

**Format**:
```markdown
Context:
- [Prior phase outputs to reference]
- [Dependencies on other specialists]
```

#### Context 1: Prior Work to Build On

**Examples**:
- "Reference basic analysis from //workspace/.scratch/analyze_source/basic/"
- "Build on Pass 1 results in //workspace/.scratch/pass1_results.md"
- "See initial assessment at //workspace/docs/initial_findings.md"

#### Context 2: Dependencies and Coordination

**Examples**:
- "Coordinate with Aria who is mapping workflows between these endpoints"
- "Mason is implementing related features - avoid conflicts"
- "Vera will use your output for test planning"
- "Rex is analyzing data layer - flag any data access patterns you find"

---

### Step 5: Validation Before Sending

**Objective**: Ensure delegation is complete and actionable

**Checklist**:
```markdown
✅ Task Section:
   - [ ] Phase clearly identified
   - [ ] Objective specific and measurable

✅ Requirements Section:
   - [ ] Extraction/analysis requirements specific
   - [ ] Output format detailed
   - [ ] Source file paths exact (with wildcards if needed)

✅ Deliverables Section:
   - [ ] Output file path(s) specified
   - [ ] Format requirements detailed (headings, tables, etc.)
   - [ ] Success criteria implied or stated

✅ Context Section:
   - [ ] Prior work referenced (if applicable)
   - [ ] Dependencies on other specialists noted
   - [ ] Special considerations mentioned

✅ Overall:
   - [ ] No bracketed placeholders remain
   - [ ] Specialist can execute without questions
   - [ ] Output will be usable by dependent agents
```

## Examples

### Example 1: Complete Delegation (Good Practice)

**Scenario**: Douglas delegating authentication analysis to Rex

```markdown
Task: Pass 2 - Authentication & Authorization Pattern Analysis

Requirements:
- Extract all authentication mechanisms used in the application
- Identify authorization checks and permission systems
- Document session management approaches
- Create structured markdown with sections: Auth Methods, Authorization Patterns, Session Handling
- Analyze controllers: //workspace/BusinessApp/Controllers/**/*.vb
- Check services: //workspace/BusinessApp/Services/Security/*.vb

Deliverables:
- Primary output: //workspace/.scratch/analysis/authentication_patterns.md
- Use H2 for major sections (Auth Methods, Authorization, Sessions)
- Use H3 for specific implementations
- Include code snippets for each pattern found
- Add summary table at top: Pattern → Files → Usage Count

Context:
- Build on endpoint analysis from //workspace/.scratch/features/controller_features.md
- Mason is implementing new auth features - flag any patterns that might conflict
- Vera needs this for security test planning - be thorough with edge cases
- Focus on VB.NET patterns, but note any legacy approaches that should be modernized
```

**Why this works:**
- ✅ Clear phase identification (Pass 2)
- ✅ Specific extraction targets (auth mechanisms, authorization, sessions)
- ✅ Exact file paths for analysis and output
- ✅ Detailed format requirements (headings, code snippets, summary table)
- ✅ Rich context (prior work, dependencies, focus areas)

---

### Example 2: Bad Delegation (What Not to Do)

```markdown
Task: Look at the authentication stuff

Requirements:
- Check how auth works
- Make it look nice

Deliverables:
- Some markdown file

Context:
- We need this for something
```

**Problems:**
- ❌ No specific phase identification
- ❌ Vague requirements ("auth stuff", "look nice")
- ❌ No file paths specified
- ❌ No output location
- ❌ No context about dependencies or prior work

**Result**: Specialist will have questions, may produce wrong format, doesn't know where to save, can't coordinate with others.

---

### Example 3: Database Schema Extraction (Good Practice)

```markdown
Task: Pass 1 - Database Schema Extraction

Requirements:
- Extract all table definitions from SQL migration files
- Document: table name, columns (name, type, constraints), indexes, foreign keys
- Create markdown tables with consistent structure
- Analyze: //workspace/Database/Migrations/*.sql
- Group tables by functional area (Users, Orders, Products, etc.)

Deliverables:
- Save to: //workspace/.scratch/database/schema_analysis.md
- Format: H2 for functional areas, H3 for each table
- Include ERD-style relationship notes
- Add summary: Total tables, Total columns, Key relationships

Context:
- This is Pass 1 foundation work - completeness over speed
- Aria will use this for data flow mapping in Pass 2
- Rex is analyzing data access patterns - coordinate on key tables
- Flag any tables that appear unused or deprecated
```

**Why this works:**
- ✅ Clear phase (Pass 1)
- ✅ Specific extraction targets (tables, columns, indexes, FKs)
- ✅ Exact source paths (`*.sql`)
- ✅ Exact output path (`.scratch/database/`)
- ✅ Detailed format (H2/H3 structure, ERD notes, summary)
- ✅ Rich context (dependencies, coordination, special flags)

## Template Variations

### Variation 1: Quick Analysis (Streamlined)

For simple, time-bounded tasks:

```markdown
Task: Quick Assessment - API Endpoint Count

Requirements:
- Count total API endpoints in //workspace/Controllers/**/*.vb
- Categorize by: Public, Internal, Admin
- Simple table format

Deliverables:
- //workspace/.scratch/quick_count.md
- Just counts, no deep analysis
```

---

### Variation 2: Complex Multi-Phase (Expanded)

For comprehensive analysis with multiple phases:

```markdown
Task: Pass 3 - Integration Pattern Analysis and Modernization Recommendations

Requirements:
- Analyze integration patterns between BusinessApp modules
- Extract: API calls, database queries, service dependencies, message passing
- Document current state vs modern patterns (async/await, DI, etc.)
- Create comparison tables: Current Pattern → Modern Alternative → Migration Effort
- Source locations:
  * Controllers: //workspace/BusinessApp/Controllers/**/*.vb
  * Services: //workspace/BusinessApp/Services/**/*.vb
  * Data Access: //workspace/BusinessApp/DAL/**/*.vb

Deliverables:
- Primary analysis: //workspace/.scratch/analysis/integration_patterns.md
- Recommendations: //workspace/.scratch/analysis/modernization_recommendations.md
- Format requirements:
  * H2: Major integration areas (API, Database, Services, Messaging)
  * H3: Specific patterns found
  * Tables: Current vs Modern comparison
  * Code examples: Show current pattern + modern alternative
  * Priority matrix: Value vs Effort for each recommendation

Context:
- Build on Pass 1 (features) and Pass 2 (architecture) outputs:
  * //workspace/.scratch/features/controller_features.md
  * //workspace/.scratch/architecture/system_architecture.md
- Coordinate with:
  * Mason: Implementing new features - flag patterns he should follow
  * Vera: Testing strategy - note testability improvements from modernization
  * Aria: Architecture vision - align recommendations with her direction
- Timeline: This feeds into executive summary for stakeholder review
- Focus: Practical migrations (avoid theoretical perfection)
```

## Discovery-First Delegation Pattern

### The Reality

You often DON'T know where things are in the codebase yet. Assuming file locations leads to failed delegations and wasted effort.

### The Solution: 3-Phase Pattern

**Phase 1: Discovery (Reconnaissance)**
- Goal: Map the territory before making assumptions
- Output: Understanding of structure, locations, patterns
- Duration: Quick scan, not deep analysis

**Phase 2: Targeted Analysis**
- Goal: Extract specific information from discovered locations
- Output: Structured data, patterns, documentation
- Duration: Focused extraction based on discovery

**Phase 3: Deep Dive (Optional)**
- Goal: Detailed analysis of specific areas of interest
- Output: In-depth findings, recommendations, insights
- Duration: Thorough examination of targeted scope

### Discovery Example

**Phase 1: Discovery**
```markdown
Task: Reconnaissance - Locate API Implementation Patterns

Requirements:
- Identify where APIs are implemented in this codebase
- Find: Controllers, services, modules, or other API-hosting code
- Note: File extensions, directory structures, naming patterns
- Quick scan - breadth over depth

Deliverables:
- //workspace/.scratch/discovery/api_locations.md
- Simple list: Location → File Count → Pattern Notes

Context:
- We don't know this codebase structure yet
- This feeds Phase 2 targeted extraction
- Flag any unusual patterns or multiple API styles
```

**Phase 2: Targeted Extraction** (after reviewing discovery)
```markdown
Task: Extract API Endpoints from Discovered Locations

Requirements:
- Based on discovery, extract endpoints from:
  * //workspace/BusinessApp/Controllers/**/*.vb (23 files)
  * //workspace/BusinessApp/API/**/*.vb (8 files)
  * //workspace/Services/External/**/*.vb (4 files - third-party integrations)
- Document: endpoint path, HTTP method, parameters, return type
- Create structured markdown tables grouped by location

Deliverables:
- //workspace/.scratch/analysis/api_endpoints.md
- H2 per location category, H3 per file
- Summary table: Total endpoints by type (REST, SOAP, Internal)

Context:
- Discovery found 3 API implementation areas (not just controllers)
- Third-party integration APIs have different patterns - note differences
- This feeds Phase 3 security analysis
```

**Why This Works:**
- ✅ Discovery reveals actual structure (not assumed)
- ✅ Targeted phase uses specific paths from discovery
- ✅ No wasted effort searching wrong locations
- ✅ Captures non-obvious API locations

### When to Use Discovery-First

**✅ Use discovery-first when:**
- Working with unfamiliar codebase
- Don't know where specific code lives
- Previous assumptions proved wrong
- Multiple possible locations for same concept
- Need to understand patterns before extracting
- Risk of missing important code areas

**❌ Skip discovery when:**
- Codebase structure already mapped
- File locations verified and documented
- Working in familiar, well-known areas
- Simple, single-file tasks
- Time-critical and confident in assumptions

## Tool Specification Approaches

### The Reality

Agent personas already include their tools and capabilities. You rarely need to specify tools explicitly.

### Three Approaches

#### 1. Outcome-Focused (DEFAULT - Trust Agent)

**When to use**: Agent is expert in their domain, multiple valid approaches exist

**Example**:
```markdown
Task: Extract method signatures from codebase

Requirements:
- Extract all public method signatures from VB.NET files
- Document: method name, parameters, return type, file location
- Create structured markdown with tables
- Analyze: //workspace/BusinessApp/**/*.vb
```

**Pros**: Agent autonomy, optimal approach, flexibility

---

#### 2. Prescriptive (Specify Tools)

**When to use**: Tool choice has compliance/audit implications, testing specific tool usage

**Example**:
```markdown
Task: Extract method signatures from codebase

Requirements:
- Use `workspace_grep` to find all method definitions
- Pattern: "public.*function|sub" for VB.NET
- Use `workspace_read_lines` for context around each match
- Compile results into structured markdown
```

**Pros**: Precise control, ensures specific approach  
**Cons**: Micromanagement, limits agent problem-solving

---

#### 3. Guided Flexibility (Suggest, Don't Mandate)

**When to use**: Want to provide helpful guidance while maintaining agent autonomy

**Example**:
```markdown
Task: Extract method signatures from codebase

Requirements:
- Extract all public method signatures from VB.NET files
- Document: method name, parameters, return type, file location
- Analyze: //workspace/BusinessApp/**/*.vb

Context:
- Suggestion: `workspace_grep` with pattern might be faster than reading all files
- But use whatever approach you think is best for accuracy
- Some files are large (5000+ lines) - line reading might be more efficient
```

**Pros**: Helpful guidance, maintains autonomy, shares knowledge

## Best Practices

**✅ DO:**
- **Fill in ALL sections** - Don't leave any brackets empty
- **Be specific in Requirements** - "Extract X from Y" not "look at stuff"
- **Provide exact file paths** - Both for source and destination
- **Include relevant Context** - Prior work, dependencies, coordination
- **Specify format details** - Heading levels, table structures, code snippets
- **Define success criteria** - What makes this "done"?
- **Mention dependencies** - Who else needs this? What do they need?
- **Default to outcome-focused** - Trust specialist expertise
- **Discovery-first for unknowns** - Don't assume file locations

**❌ DON'T:**
- **Leave blanks or brackets** - Every placeholder should be filled
- **Be vague** - "Check the auth" vs "Extract authentication mechanisms from X"
- **Omit file paths** - Specialist needs to know where to look and save
- **Skip context** - Specialist needs the bigger picture
- **Assume knowledge** - Explain what specialist needs to know
- **Forget coordination** - Mention other specialists and dependencies
- **Mix multiple phases** - One delegation = one clear phase/task
- **Over-specify tools** - Unless you have specific reason
- **Assume codebase knowledge** - Use discovery phase for unfamiliar areas

## Common Mistakes and How to Fix Them

| Mistake | Example | Fix |
|---------|---------|-----|
| **Vague requirements** | "Look at the code" | "Extract all public API endpoints from //workspace/Controllers/*.vb" |
| **No output location** | "Create a markdown file" | "Save to //workspace/.scratch/features.md" |
| **Missing format specs** | "Make it readable" | "Use H2 per class, H3 per method, include parameter tables" |
| **No context** | (Context section empty) | "Build on Pass 1 analysis in //workspace/.scratch/pass1/" |
| **Multiple phases mixed** | "Extract features, analyze patterns, write recommendations" | Split into 3 separate delegations |
| **Assumed knowledge** | "Use the standard format" | "Format: H2 for modules, H3 for classes, code blocks for examples" |

## Success Criteria

Delegation is successful when:
- ✅ Specialist has everything needed to execute
- ✅ No clarifying questions required
- ✅ Output format is clear and specific
- ✅ File paths are exact and verified
- ✅ Context provides bigger picture understanding
- ✅ Dependencies and coordination are documented
- ✅ Deliverables are usable by dependent agents
- ✅ Work is resumable if interrupted

## Related Tools

- **AgentCloneTools** - Delegating to clones
- **AgentTeamTools** - Collaborating with specialists

## Related Techniques

- **TECH-001: Two-Pass Analysis System** - Uses delegation for Pass 1 and Pass 2
- **TECH-003: Workflow Documentation Formats** - Formatting guidelines for delegation instructions

## Prerequisites

- Understanding of the work to be delegated
- Knowledge of specialist agent capabilities
- Access to workspace and file structure
- Completion of discovery phase (if codebase unfamiliar)
