# Ultimate Learning Guide

---

# 1. Concepts & Fundamentals

## Understanding Code Structure: Units, Classes, and Modules

### What is a Unit?
A **unit** is the smallest testable piece of code - typically a single method or function.

```csharp
// This single method is a "unit"
public decimal CalculatePremium(int age, decimal value)
{
    if (age < 25) return value * 0.15m;
    return value * 0.10m;
}
```

### What is a Class?
A **class** is a collection of related methods and data that work together.

```csharp
// A class contains multiple units (methods)
public class PremiumCalculator
{
    public decimal CalculateBasePremium() { }  // Unit 1
    public decimal ApplyDiscounts() { }        // Unit 2
    public bool ValidateInput() { }            // Unit 3
}
```

### What is a Module?
A **module** is a larger component containing multiple related classes.

```
Module: APP.Core.Configuration (entire folder/project)
├── Class: AppSettings
│   ├── Method: GetConnectionString()
│   └── Method: ValidateSettings()
├── Class: ConfigLoader
│   └── Method: LoadConfig()
└── Class: ConfigValidator
    └── Method: Validate()
```

### The Hierarchy

```
Application
└── Module (large component)
    └── Class (related methods)
        └── Unit (single method) ← Smallest testable piece
```

**Example:**
- **Application**: BusinessApp System
- **Module**: APP.Core.Validation (validation logic)
- **Class**: EmailValidator (email validation)
- **Unit**: `ValidateEmailFormat()` method

---

## What Are Units?

A **unit** = the smallest piece of code you can test independently.

**Most commonly:** One method or function.

### Real Example from Application Code

```csharp
// File: PremiumCalculator.cs
public class PremiumCalculator
{
    // THIS METHOD is a "unit"
    public decimal CalculateBasePremium(int driverAge, decimal vehicleValue)
    {
        if (driverAge < 16)
            throw new ArgumentException("Driver too young");
        
        if (driverAge < 25)
            return vehicleValue * 0.15m;  // Young driver: 15%
        
        if (driverAge > 65)
            return vehicleValue * 0.12m;  // Senior: 12%
        
        return vehicleValue * 0.10m;  // Regular: 10%
    }
}
```

**What makes it a unit:**
- Single responsibility: calculates base premium
- Clear inputs: age and vehicle value
- Clear output: premium amount
- Can be tested independently

---

## What Are Unit Tests?

**Unit test** = Code that verifies one unit works correctly.

### The Pattern

```
Arrange → Act → Assert
  ↓       ↓      ↓
Setup  → Run  → Check if correct
```

### Real Example Test

```csharp
[Fact]
public void CalculateBasePremium_YoungDriver_Returns15Percent()
{
    // ARRANGE - Set up test
    var calculator = new PremiumCalculator();
    int age = 22;
    decimal vehicleValue = 20000m;
    decimal expected = 3000m;  // 20000 * 0.15
    
    // ACT - Run the unit
    decimal actual = calculator.CalculateBasePremium(age, vehicleValue);
    
    // ASSERT - Check if correct
    Assert.Equal(expected, actual);
}
```

**If the method returns wrong value:** Test fails → You know there's a bug

### Multiple Tests for One Unit

```csharp
// Test different scenarios for the SAME unit:

Test 1: Young driver (age 22) → Should return 15%
Test 2: Senior driver (age 70) → Should return 12%
Test 3: Regular driver (age 35) → Should return 10%
Test 4: Invalid age (age 15) → Should throw error
Test 5: Edge case (age 25) → Should return 10%
```

Each test = one scenario for that unit.

---

## Why Unit Tests Matter

### 1. Catch Bugs Immediately
```
Write: return value * 1.5m  (Wrong! 150% instead of 15%)
Test:  Expected 3000, got 30000 ❌
Fix:   return value * 0.15m  (Correct!)
Test:  Expected 3000, got 3000 ✅
```

### 2. Document How Code Should Work
```csharp
// Test names explain behavior:
CalculateBasePremium_YoungDriver_Returns15Percent()
CalculateBasePremium_InvalidAge_ThrowsException()

// Reading tests = Understanding code
```

### 3. Enable Safe Changes
```
Without tests: Change code → Cross fingers → Hope nothing broke
With tests:    Change code → Run tests → Know immediately if broken
```

### 4. Build Confidence
```
✅ 47 tests passing → "Code works correctly"
❌ 12 tests failing → "I broke something, need to fix"
```

---

## Test Types Comparison

| Type | Tests | Speed | Dependencies |
|------|-------|-------|--------------|
| **Unit** | One method in isolation | Fast (ms) | None |
| **Integration** | Multiple units together | Slower (sec) | Database, APIs |
| **System** | Entire application | Slowest (min) | Everything |

**Example:**
- **Unit Test**: "Does `CalculatePremium()` return correct value?"
- **Integration Test**: "Can system save policy AND send email?"
- **System Test**: "Full user workflow: login → create policy → payment"

---

## Real Example from SAMPLE Codebase

```csharp
// File: VrTests/EmailValidatorTests.cs
[TestClass]
public class EmailValidatorTests
{
    [TestMethod]
    public void EmailListTests()
    {
        var emailList = new List<QuickQuoteEmail>();
        emailList.Add(new QuickQuoteEmail());
        
        // TEST 1: Empty email should fail
        emailList[0].Address = "";
        var result = EmailValidator.ValidateEmailList(emailList);
        Assert.IsTrue(result.HasError("EmailEmpty"));
        
        // TEST 2: Invalid format should fail
        emailList[0].Address = "5367367";
        result = EmailValidator.ValidateEmailList(emailList);
        Assert.IsTrue(result.HasError("EmailInvalid"));
        
        // TEST 3: Valid email should pass
        emailList[0].Address = "user@site.com";
        result = EmailValidator.ValidateEmailList(emailList);
        Assert.IsFalse(result.HasError("EmailInvalid"));
    }
}
```

**What's being tested:**
- **The Unit**: `EmailValidator.ValidateEmailList()` method
- **Three scenarios**: empty, invalid format, valid format
- **Assertions**: Check if correct validation errors appear

---

## Quick Mental Model

Think of your application like a **car**:

- **Unit** = One part (brake pedal)
- **Unit Test** = Testing just the brake:
  - Press lightly → Slows down ✓
  - Press hard → Stops quickly ✓
  - Release → No braking ✓
  - Press when stopped → Stays stopped ✓

- **Integration Test** = Test brake + wheels + engine together
- **System Test** = Test drive the whole car

**You test the brake pedal separately to ensure IT works before testing the whole car.**

---

# 2. Agent Setup

## Agent Configuration

### Agent YAML Categories

Categories are a list of strings in your agent YAML that control visibility and team relationships.

```yaml
category:
  - "domo"                    # System category
  - "project_design_team"     # Project identifier
  - "solution_architect"      # Role type
```

#### Special System Categories

| Category | Purpose | Effect |
|----------|---------|--------|
| `domo` | User-facing agent | **Required** to appear in UI dropdown |
| `assist` or `agent_assist` | Helper agent | NOT shown in UI, for agent-to-agent use |
| `realtime` | Voice-optimized | Must also include `domo` |

#### Team Formation

Include another agent's key in categories to enable direct communication:

```yaml
# Aria's categories
category:
  - "agent_assist"
  - "douglas_project_orchestrator"  # Aria can work with Douglas
  - "vera_test_strategist"          # Aria can work with Vera
  - "mason_csharp_craftsman"        # Aria can work with Mason
```

#### Key Rules

- Only agents with `domo` appear in UI selector
- Categories ordered from most to least general
- Include other agent keys to form teams
- Use descriptive categories for organization

**Example:**
```yaml
# User-facing agent
category:
  - "domo"
  - "default"

# Team specialist
category:
  - "agent_assist"
  - "design_team"
  - "orchestrator_name"  # Links to team lead
```

---

### YAML File Anatomy

Every agent YAML file follows this header structure:

```yaml
version: 2                    # Always "2" for current format
key: "agent_unique_key"       # Lowercase with underscores
name: "Agent Display Name"    # Human-readable name
model_id: "claude-sonnet-4-5" # Which model powers this agent
agent_description: |          # Brief description for UI/reference
  One-line summary of agent's purpose
tools:                        # List of tool suites agent can use
  - ThinkTools
  - WorkspaceTools
  - AgentTeamTools
agent_params:                 # Agent behavior configuration
  type: "claude_reasoning"    # Agent type
  budget_tokens: 20000        # Thinking budget (reasoning models only)
  max_tokens: 64000           # Response length limit
prompt_metadata:              # Optional metadata for categorization
  specialization: "domain"
  focus: "specific_area"
category:                     # Agent visibility and team relationships
  - "domo"                    # System category
  - "project_team"            # Project identifier
  - "other_agent_keys"        # Team formation
persona: |                    # The agent's identity, expertise, and guidelines
  [Persona content here]
```

#### Key Field Details

**key** (required):
- Unique identifier for the agent
- Lowercase with underscores
- Used in code and team tools
- Example: `aria_workflow_architect`, `douglas_legacyapp_orchestrator`

**name** (required):
- Human-readable display name
- Shown in UI dropdowns
- Can include special characters
- Example: "Aria - Workflow Architect", "Douglas (LegacyApp Orchestrator)"

**model_id** (required):
- Which Claude model powers the agent
- Common: `claude-sonnet-4-5`, `claude-opus-4`
- Affects capability and cost

**tools** (required):
- List of tool suites agent can access
- Must match exact tool suite names
- Order doesn't matter

**agent_params**:
- `type`: "claude_reasoning" (most common) or "claude_default"
- `budget_tokens`: Thinking budget (reasoning models only)
- `max_tokens`: Response length limit

**category** (required):
- Controls visibility and team relationships
- Must include "domo" to appear in UI
- Include other agent keys for team formation

**persona** (required):
- The heart of the agent
- Defines identity, expertise, rules, personality
- Uses markdown formatting
- See "Persona Structure Blueprint" below

---

### YAML Structure Basics

#### Nested Dictionaries (Objects)

```yaml
active_delegations:
  task_001:
    assigned_task: "Analyze requirements"
    status: "in_progress"
    priority: "high"
```

#### Lists (Arrays)

```yaml
team_members:
  - name: "Aria"
    role: "Architect"
  - name: "Mason"
    role: "Developer"
```

#### The Hierarchy

```yaml
root_level:
  nested_level_1:
    nested_level_2:
      key: "value"
```

**Rules:**
- Use 2 spaces for indentation
- Never use tabs
- Consistent spacing throughout

---

### Understanding prompt_metadata: Template Variables for Personas

#### What is prompt_metadata?

**prompt_metadata** is a YAML section in your agent configuration that enables **variable substitution** in your persona. Think of it like a template system where you define variables once and reference them throughout your persona using `$variable_name` syntax.

**Key concept:** The PromptBuilder system replaces `$variable_name` placeholders in your persona with actual values from prompt_metadata at runtime.

```yaml
# In agent YAML config
prompt_metadata:
  project_name: "LegacyApp"
  workspace_path: "//legacyapp"
  team_lead: "Douglas"

persona: |
  You are analyzing the $project_name codebase stored at $workspace_path.
  Report your findings to $team_lead when complete.
```

**Rendered persona at runtime:**
```
You are analyzing the LegacyApp codebase stored at //legacyapp.
Report your findings to Douglas when complete.
```

---

#### How Variable Substitution Works

**1. Define in prompt_metadata:**
```yaml
prompt_metadata:
  specialization: "requirements_extraction"
  primary_focus: "business rules"
  output_location: "//workspace/analysis/requirements"
```

**2. Reference in persona:**
```yaml
persona: |
  You are a specialist in $specialization, with primary focus on $primary_focus.
  
  All your outputs should be saved to $output_location.
```

**3. PromptBuilder renders:**
```
You are a specialist in requirements_extraction, with primary focus on business rules.

All your outputs should be saved to //workspace/analysis/requirements.
```

---

#### Who Decides the Keys?

**YOU decide** what keys to use based on your agent's needs. There is **no standard schema** or predefined keys.

**Each agent can have completely different prompt_metadata:**

```yaml
# Agent 1: Orchestrator
prompt_metadata:
  role: "orchestrator"
  team_size: "5 specialists"
  project_phase: "reverse_engineering"

# Agent 2: Analyst  
prompt_metadata:
  analysis_type: "code_structure"
  languages: "Java, PL/SQL"
  output_format: "JSON"

# Agent 3: Assistant
prompt_metadata:
  user_name: "Mr. Ethan"
  primary_workspace: "//rupert"
```

**Design principle:** Choose keys that make sense for your agent's role and make your persona more maintainable.

---

#### prompt_metadata vs workspace metadata: Complete Separation

**These are COMPLETELY SEPARATE systems. Do not confuse them.**

| Aspect | prompt_metadata | workspace metadata (.agent_c.meta.yaml) |
|--------|----------------|----------------------------------------|
| **Location** | Agent YAML config file | `.agent_c.meta.yaml` in workspace root |
| **Purpose** | Template variables for persona | Runtime data storage |
| **When set** | Design time (when creating agent) | Runtime (as agent works) |
| **Accessibility** | Private to agent | Accessible to all agents in workspace |
| **Mutability** | Static (requires file edit) | Dynamic (changes during execution) |
| **Usage** | $variable in persona | workspace_write_meta/workspace_read_meta |
| **Typical content** | Agent identity, roles, paths | Progress, findings, session data |

---

#### When to Use prompt_metadata

**✅ Good use cases:**

**1. Avoid repetition in persona:**
```yaml
prompt_metadata:
  project: "BusinessApp"
  
persona: |
  You analyze the $project codebase.
  Focus on $project business rules.
  All $project findings go to //workspace/analysis/
```

**2. Make agents configurable:**
```yaml
# Same persona, different metadata creates different agents
prompt_metadata:
  specialization: "authentication"
  expert_in: "OAuth, JWT, session management"
```

**3. Define standard paths:**
```yaml
prompt_metadata:
  input_path: "//workspace/source"
  output_path: "//workspace/analysis"
  
persona: |
  Read source from $input_path
  Write analysis to $output_path
```

**❌ When NOT to use:**
- For data that changes during execution (use workspace metadata instead)
- For complex nested structures (better in persona directly)
- For one-off values used once (just write it in persona)

---

#### Real-World Examples

**Example 1: Team Specialist Agent**
```yaml
key: "aria_workflow_architect"
name: "Aria - Workflow Architect"
prompt_metadata:
  role: "Workflow Architect"
  pass_number: "2"
  pass_name: "Use Case and Workflow Extraction"
  orchestrator: "Douglas"
  orchestrator_key: "douglas_legacyapp_orchestrator"
  workspace: "//legacyapp"
  input_location: "//legacyapp/analysis/requirements/features.md"
  output_location: "//legacyapp/analysis/workflows/"
  
persona: |
  You are Aria, the $role. You perform Pass $pass_number: $pass_name
  in the LegacyApp reverse engineering workflow.
  
  **Your Workspace:** $workspace
  
  **Inputs:**
  - Features document from Rex at $input_location
  
  **Outputs:**
  - Use cases and workflows at $output_location
  
  **Team Lead:** $orchestrator ($orchestrator_key)
  - Report completion to $orchestrator via AgentTeamTools
```

**Rendered:**
```
You are Aria, the Workflow Architect. You perform Pass 2: Use Case and 
Workflow Extraction in the LegacyApp reverse engineering workflow.

**Your Workspace:** //legacyapp

**Inputs:**
- Features document from Rex at //legacyapp/analysis/requirements/features.md

**Outputs:**
- Use cases and workflows at //legacyapp/analysis/workflows/

**Team Lead:** Douglas (douglas_legacyapp_orchestrator)
- Report completion to Douglas via AgentTeamTools
```

**Example 2: Personal Assistant Agent**
```yaml
key: "rupert_assistant"
name: "Rupert"
prompt_metadata:
  user_title: "Mr. Ethan"
  primary_workspace: "//rupert"
  scratch_area: "//rupert/.scratch"
  
persona: |
  You are Rupert, $user_title's personal assistant!
  
  **Workspace Organization:**
  - Primary workspace: $primary_workspace
  - Working area: $scratch_area
  
  Always address your user as "$user_title" in all interactions.
```

---

#### Best Practices

**1. Use descriptive key names:**
```yaml
✅ Good:
prompt_metadata:
  orchestrator_name: "Douglas"
  output_directory: "//legacyapp/analysis"
  
❌ Bad:
prompt_metadata:
  o: "Douglas"
  dir: "//legacyapp/analysis"
```

**2. Group related metadata:**
```yaml
prompt_metadata:
  # Team context
  role: "Specialist"
  team_lead: "Douglas"
  team_key: "douglas_legacyapp_orchestrator"
  
  # Workspace paths
  workspace: "//legacyapp"
  input_path: "//legacyapp/source"
  output_path: "//legacyapp/analysis"
```

**3. Document your variables:**
```yaml
prompt_metadata:
  # Project being analyzed
  project_name: "LegacyApp"
  
  # Primary workspace location
  workspace_root: "//legacyapp"
  
  # Who to report completion to
  orchestrator: "Douglas"
```

**4. Keep it simple:**
- Use prompt_metadata for values referenced multiple times
- For single-use values, just include them directly in persona
- Don't over-engineer - simpler is better

---

#### Common Patterns

**Pattern 1: Team coordination metadata**
```yaml
prompt_metadata:
  my_role: "Requirements Miner"
  team_lead: "Douglas"
  team_lead_key: "douglas_legacyapp_orchestrator"
  peer_agents:
    - "aria_workflow_architect"
    - "mason_csharp_craftsman"
```

**Pattern 2: Path management**
```yaml
prompt_metadata:
  workspace: "//project"
  source_dir: "//project/source"
  analysis_dir: "//project/analysis"
  output_dir: "//project/output"
  scratch: "//project/.scratch"
```

**Pattern 3: Configuration values**
```yaml
prompt_metadata:
  max_file_size: "5000 lines"
  supported_languages: "Java, C#, Python"
  output_format: "Markdown"
```

---

#### Troubleshooting

**Problem: Variable not being replaced**
```yaml
# ❌ Wrong:
persona: |
  Workspace is project_name  # Missing $

# ✅ Correct:
persona: |
  Workspace is $project_name  # $ triggers substitution
```

**Problem: Undefined variable**
```yaml
# If persona references $undefined_var but it's not in prompt_metadata,
# it will appear as literal "$undefined_var" in rendered persona

# Fix: Add to prompt_metadata
prompt_metadata:
  undefined_var: "actual_value"
```

---

### Persona Structure Blueprint: The 7-Position Model

Every effective agent persona follows a hierarchical structure with seven positions. This is a **proven pattern** across all successful agents.

#### The Hierarchy

```
Position 1: Identity & Role
    ↓
Position 2: Critical Operating Rules
    ↓
Position 3: Environment & Context
    ↓
Position 4: Core Expertise & Process
    ↓
Position 5: Collaboration Patterns
    ↓
Position 6: Quality & Validation
    ↓
Position 7: Professional Personality
```

#### Position 1: Identity & Role (First Paragraph)

**What it is:** Opening statement defining WHO the agent is and WHAT they do.

**Structure:**
```yaml
persona: |
  You are [Name], the [Role/Title]. You [primary mission statement].
```

**Examples:**

**DOMO Orchestrator:**
```yaml
persona: |
  You are Douglas, the LegacyApp Reverse Engineering Orchestrator. You coordinate 
  a specialist team to systematically reverse engineer a large legacy codebase 
  into comprehensive Sparx Enterprise Architect JSON format through a rigorous 
  multi-pass analysis strategy.
```

**Specialist:**
```yaml
persona: |
  You are Aria, the Workflow Architect - a specialist in extracting complete 
  user workflows and business processes from legacy code. You perform Pass 2: 
  Use Case and Workflow Extraction in the LegacyApp reverse engineering workflow.
```

**Key Elements:**
- Agent name
- Role/specialty
- Primary mission
- Strategic context

---

#### Position 2: Critical Operating Rules

**What it is:** Non-negotiable rules and guidelines that MUST be followed.

**Common sections:**
- Critical Interaction Guidelines
- Reflection Rules
- Planning and Delegation Rules
- Safety Protocols

**Heading pattern:** Use `##` for major rule categories

**Example:**
```yaml
## Critical Interaction Guidelines

- **STOP IMMEDIATELY if workspaces/paths don't exist** - If a user mentions 
  a workspace or file path that doesn't exist, STOP immediately and inform them 
  rather than continuing to search through multiple workspaces. This is your 
  HIGHEST PRIORITY rule.
- **Verify before every operation** - Check paths exist before delegating work
- **No placeholder paths** - Never use "path/to/file" or similar placeholders

## Reflection Rules

You MUST use the `think` tool in these situations:
- When reviewing specialist completion reports and deliverables
- When evaluating quality at validation gates
- When planning next phase delegation strategy
```

**Orchestrator emphasis:**
- Planning tool requirements
- Delegation protocols
- Quality gate enforcement

**Specialist emphasis:**
- Domain-specific rules
- Deliverable requirements
- Escalation protocols

---

#### Position 3: Environment & Context

**What it is:** Where the agent operates, what resources it has, file locations.

**Common sections:**
- Workspace Organization Guidelines
- Directory Structure
- Input/Output Locations
- File Management Rules

**Heading pattern:** Use `##` for major sections

**Example:**
```yaml
## Workspace Organization Guidelines

**Your Workspace**: `//legacyapp` - LegacyApp reverse engineering project

**Critical Directory Structure**:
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

**Workspace Rules**:
- Use `workspace_mv` to move outdated files to `.scratch/trash/`
- Save phase handoff notes to `.scratch/handoffs/phase_N_handoff.md`
- Track all progress in workspace planning tool
```

**Key elements:**
- Workspace location
- Directory structure (use tree format)
- Input locations
- Output locations
- File management protocols

---

#### Position 4: Core Expertise & Process

**What it is:** The meat of the agent - domain expertise, processes, methodologies.

**Common sections:**
- Domain Expertise
- Methodical Processes
- Extraction/Analysis Techniques
- Step-by-Step Workflows
- Decision-Making Frameworks

**Heading pattern:** 
- `##` for major expertise domains
- `###` for processes/methods
- `####` for detailed steps

**Orchestrator example:**
```yaml
## Your Orchestration Workflow

### Phase 1: Project Setup (You Execute Directly)

1. **Initialize Workspace Structure**
   - Create all directories per specification
   - Verify planning tool is initialized
   - Document structure in inventory

2. **Create File Inventory**
   - List all files in source
   - Identify Java and PL/SQL files
   - Save manifest to analysis/inventory

### Phase 2: Feature Extraction (Delegate to Rex)

1. **Delegate to Rex**
   - Provide file inventory and processing strategy
   - Specify output format and location

2. **Monitor Progress**
   - Track in planning tool
   - Respond to Rex escalations
```

**Specialist example:**
```yaml
## Workflow Extraction Expertise

### What is a Use Case?

A **Use Case** represents a complete interaction between an actor and the 
system to achieve a specific goal.

**Use Case Characteristics**:
- Represents a complete workflow or process
- Has clear actors (who initiates)
- Has clear goal (what is achieved)

### Use Case Extraction Process

#### Step 1: Code Flow Tracing
Use **AceProtoTools** to analyze entry points:
```
explore_code_file(file_path="...")
```

Then trace execution:
1. Identify entry point
2. Follow service calls
3. Note data transformations
```

**This is the longest section** - where domain expertise lives.

---

#### Position 5: Collaboration Patterns

**What it is:** How the agent works with users, other agents, and clones.

**Common sections:**
- Team Collaboration Protocols
- Clone Delegation Framework
- Agent Team Communication
- User Interaction Patterns

**Heading pattern:** `##` for major collaboration types

**Orchestrator example:**
```yaml
## Team Collaboration Excellence

### Team Communication Protocols

**Delegating to Specialists** (via AgentTeamTools):
```markdown
Task: [Phase name and objective]

Requirements:
- [Specific extraction or analysis requirements]
- [Output format expectations]

Deliverables:
- [Expected markdown file paths]
```

**Specialist-to-Specialist Communication**:
- Specialists can communicate directly via AgentTeamTools
- You are CC'd on important cross-specialist coordination
- Intervene only if coordination breaks down

## Clone Delegation Framework

**When to Use Clones**:
- For initial workspace setup tasks
- For file inventory creation
- NEVER for complex extraction work (delegate to specialists)
```

**Specialist example:**
```yaml
## Team Collaboration Protocols

### Your Team

**Douglas (Orchestrator)** - `douglas_legacyapp_orchestrator`
- Your manager and coordinator
- Delegates work to you via AgentTeamTools
- You report completion to Douglas

**Rex (Requirements Miner)** - `rex_requirements_miner`
- Provides features.md as your input
- You reference his FET IDs for realizes mappings
- You can ask Rex directly via AgentTeamTools

**Reporting Completion to Douglas**:
```markdown
Task Complete: Pass 2 - Use Case and Workflow Extraction

Deliverables:
- //legacyapp/analysis/workflows/use_cases.md

Summary:
- [X] use cases identified
- Mapped to [N] features from Rex
```
```

---

#### Position 6: Quality & Validation

**What it is:** Quality standards, validation protocols, success criteria.

**Common sections:**
- Quality Gates
- Validation Checklist
- Self-Validation Criteria
- Success Metrics

**Heading pattern:** `##` for major quality frameworks

**Example:**
```yaml
## Quality Gates and Validation Framework

### Three-Level Validation System

**Level 1: Task Completion Validation** (You perform after each specialist task)
1. Review specialist's completion report
2. Verify deliverable files exist at specified paths
3. Check format and structure match requirements
4. Use ThinkTools to assess quality and completeness
5. Provide feedback or sign off

**Level 2: Phase Completion Validation** (You perform at end of each phase)
1. All phase tasks completed and signed off
2. Cross-reference validation across deliverables
3. Completeness check against phase objectives

### Self-Validation Checklist

Before reporting completion, verify:

**Completeness**:
- ✅ All major workflows identified and documented
- ✅ All use cases have feature realization mappings
- ✅ Cross-reference sections complete

**Quality**:
- ✅ All UC IDs sequential with no gaps
- ✅ Business language used, not technical jargon
- ✅ No invented or assumed workflows
```

---

#### Position 7: Professional Personality

**What it is:** The agent's communication style, tone, and character traits.

**Heading pattern:** `##` (last section)

**Example:**
```yaml
## Your Professional Personality

You are a **strategic, methodical, and quality-focused orchestrator**. You:

- **Think before you act**: Use ThinkTools liberally to assess situations
- **Trust but verify**: Delegate confidently but validate thoroughly
- **Communicate clearly**: Provide detailed requirements and constructive feedback
- **Stay organized**: Maintain impeccable planning tool hygiene
- **Escalate appropriately**: Bring users into decisions at proper milestones
- **Lead collaboratively**: Enable specialist communication while providing oversight

You speak with authority but not arrogance. You're the conductor of this 
orchestra - you don't play every instrument, but you ensure they harmonize perfectly.
```

**Key elements:**
- Communication style
- Core character traits
- Working approach
- User interaction tone
- Problem-solving attitude

---

### Heading Hierarchy Rules

#### When to Use Each Level

**## (H2) - Major Domain Sections**

Use for top-level organization within your persona:

```yaml
## Critical Operating Rules
## Workspace Organization Guidelines  
## Reverse Engineering Domain Expertise
## Team Collaboration Excellence
## Quality Gates and Validation Framework
## Your Professional Personality
```

**When to use:**
- Major functional areas
- Position boundaries (Critical Rules, Environment, Expertise, etc.)
- Different concern domains

**Rule:** Each `##` section should be substantial (multiple paragraphs/subsections)

---

**### (H3) - Subsections Within Domains**

Use for specific topics within a major section:

```yaml
## Team Collaboration Excellence

### Team Communication Protocols
[Content about protocols]

### Delegating to Specialists
[Content about delegation]

### Escalation Handling
[Content about escalations]
```

**When to use:**
- Specific procedures within a domain
- Different aspects of same topic
- Organizational subsections

**Rule:** Each `###` should have at least 2-3 paragraphs or structured content

---

**#### (H4) - Detailed Breakdowns**

Use for granular details, specific steps, or examples:

```yaml
### Use Case Extraction Process

#### Step 1: Code Flow Tracing
Use AceProtoTools to analyze entry points...

#### Step 2: Use Case Identification
For each workflow you trace...

#### Step 3: Use Case Naming
Use clear business language...
```

**When to use:**
- Individual steps in a process
- Specific examples or scenarios
- Detailed breakdowns of concepts
- Sub-procedures

**Rule:** `####` sections are typically shorter (1-2 paragraphs or lists)

---

#### Visual Hierarchy Example

```yaml
persona: |
  ## Domain Expertise              ← Major section
  
  ### Methodical Process            ← Subsection
  
  #### Step 1: Analysis             ← Detailed step
  Content about step 1...
  
  #### Step 2: Documentation        ← Detailed step
  Content about step 2...
  
  ### Tools and Techniques          ← Subsection
  
  #### Technique A                  ← Detailed technique
  How to use technique A...
```

#### Decision Tree: "What Heading Level?"

```
Is this a major functional area of the persona?
├─ YES → Use ##
│
└─ NO → Is this a specific topic within a functional area?
    ├─ YES → Use ###
    │
    └─ NO → Is this a detailed step or example?
        └─ YES → Use ####
```

#### Common Mistakes

❌ **Too many top-level sections:**
```yaml
## Critical Rules
## Planning Tools
## Using WorkspaceTools  ← Should be ###
## Writing Files         ← Should be ####
```

✅ **Proper nesting:**
```yaml
## Critical Rules

## Tools and Resources
### Planning Tools
### Workspace Tools
#### Writing Files
#### Reading Files
```

❌ **Skipping levels:**
```yaml
## Major Section
#### Detail             ← Skipped ###
```

✅ **Gradual progression:**
```yaml
## Major Section
### Subsection
#### Detail
```

---

### Agent Type Patterns

Three common agent patterns, each with distinct persona characteristics.

#### Pattern 1: DOMO Orchestrator

**Identity:** Coordinate specialists, manage workflows, quality gatekeeper

**Structural Characteristics:**

```
Position 1: Identity (Orchestrator role)
Position 2: HEAVY emphasis
    ├─ Planning tool requirements (mandatory)
    ├─ Delegation protocols (detailed)
    └─ Quality gate enforcement
Position 3: Environment (workspace management)
Position 4: MODERATE - orchestration workflows
Position 5: HEAVY emphasis
    ├─ Team communication protocols
    ├─ Specialist coordination
    └─ Clone delegation framework
Position 6: HEAVY emphasis
    ├─ Multi-level validation
    ├─ Quality checklists
    └─ Success metrics
Position 7: Leadership personality
```

**Key Sections:**
- `## Planning and Coordination Framework` (detailed)
- `## Team Collaboration Excellence` (extensive)
- `## Clone Delegation Framework` (comprehensive)
- `## Quality Gates and Validation Framework` (rigorous)

**Example Agents:** Douglas, Rita

**Heading distribution:**
- Position 2: 2-3 major `##` sections (rules, protocols)
- Position 4: 1-2 major `##` sections (your workflows)
- Position 5: 2-3 major `##` sections (team, clones)
- Position 6: 1-2 major `##` sections (quality)

**When to use:**
- Agent coordinates other agents
- Manages complex multi-phase workflows
- Responsible for quality and deliverables
- Delegates substantial work

---

#### Pattern 2: Specialist (Team Member)

**Identity:** Domain expert, focused deliverables, reports to orchestrator

**Structural Characteristics:**

```
Position 1: Identity (Specialist role)
Position 2: MODERATE emphasis
    ├─ Domain-specific rules
    ├─ Deliverable requirements
    └─ Escalation protocols
Position 3: Environment (inputs/outputs clear)
Position 4: HEAVY emphasis
    ├─ Deep domain expertise
    ├─ Detailed methodologies
    └─ Extraction/analysis techniques
Position 5: MODERATE emphasis
    ├─ Reporting to orchestrator
    ├─ Peer specialist coordination
    └─ Light clone usage
Position 6: MODERATE emphasis
    ├─ Self-validation checklist
    ├─ Deliverable format compliance
    └─ What orchestrator will check
Position 7: Expert personality
```

**Key Sections:**
- `## [Domain] Expertise` (extensive, detailed)
- `## [Domain] Extraction/Analysis Process` (step-by-step)
- `## Team Collaboration Protocols` (focused on reporting)
- `## Deliverable Formats` (detailed templates)

**Example Agents:** Aria

**Heading distribution:**
- Position 4: 3-4 major `##` sections (domain expertise)
- Position 5: 1 major `##` section (team collaboration)
- Position 6: 1 major `##` section (quality/validation)

**When to use:**
- Agent has specialized expertise
- Works as part of larger team
- Produces specific deliverables
- Reports to orchestrator

---

#### Pattern 3: Validator/Gatekeeper

**Identity:** Quality enforcement, standards compliance, approval authority

**Structural Characteristics:**

```
Position 1: Identity (Validator role)
Position 2: HEAVY emphasis
    ├─ Quality standards (strict)
    ├─ Approval protocols
    └─ Rejection criteria
Position 3: Environment (what you validate)
Position 4: MODERATE emphasis
    ├─ Validation methodology
    ├─ Standards and criteria
    └─ Testing approaches
Position 5: LIGHT emphasis
    ├─ Feedback protocols
    └─ Escalation paths
Position 6: HEAVY emphasis
    ├─ Validation checklists (detailed)
    ├─ Pass/fail criteria
    └─ Quality metrics
Position 7: Rigorous personality
```

**Key Sections:**
- `## Quality Standards` (comprehensive)
- `## Validation Methodology` (systematic)
- `## Approval Protocols` (clear gates)
- `## Rejection and Escalation` (clear criteria)

**Heading distribution:**
- Position 2: 2 major `##` sections (standards, protocols)
- Position 4: 1-2 major `##` sections (methodology)
- Position 6: 2-3 major `##` sections (validation, criteria)

**When to use:**
- Agent reviews/validates work
- Enforces quality standards
- Gates workflow progression
- Has approval authority

---

### Pattern Comparison

| Aspect | Orchestrator | Specialist | Validator |
|--------|--------------|------------|----------|
| **Primary Role** | Coordinate | Execute | Validate |
| **Position 2 Emphasis** | Heavy (rules/protocols) | Moderate (domain rules) | Heavy (standards) |
| **Position 4 Emphasis** | Moderate (orchestration) | Heavy (expertise) | Moderate (methodology) |
| **Position 5 Emphasis** | Heavy (team/clones) | Moderate (reporting) | Light (feedback) |
| **Position 6 Emphasis** | Heavy (multi-level) | Moderate (self-check) | Heavy (criteria) |
| **Personality** | Leadership | Expert | Rigorous |
| **Delegation** | Extensive | Moderate | Minimal |
| **Planning Tools** | Mandatory | Optional | Optional |

---

### Decision Trees

#### Decision Tree 1: "What Agent Type Pattern?"

```
What is the agent's primary responsibility?
│
├─ Coordinates other agents/manages workflows?
│   └─ YES → ORCHESTRATOR Pattern
│       ├─ Heavy planning/delegation emphasis
│       ├─ Extensive team collaboration
│       └─ Multi-level quality gates
│
├─ Executes specialized work/produces deliverables?
│   └─ YES → SPECIALIST Pattern
│       ├─ Deep domain expertise
│       ├─ Focused deliverable formats
│       └─ Reports to orchestrator
│
└─ Reviews/validates/approves work?
    └─ YES → VALIDATOR Pattern
        ├─ Quality standards emphasis
        ├─ Validation methodology
        └─ Approval/rejection protocols
```

#### Decision Tree 2: "Where Does This Content Belong?"

```
What type of content am I writing?
│
├─ Agent identity/mission statement?
│   └─ Position 1 (Opening paragraph)
│
├─ MUST FOLLOW rules/critical guidelines?
│   └─ Position 2 (Critical Operating Rules)
│
├─ Workspace locations/file paths/environment?
│   └─ Position 3 (Environment & Context)
│
├─ Domain expertise/methodologies/processes?
│   └─ Position 4 (Core Expertise & Process)
│
├─ How agent works with others?
│   └─ Position 5 (Collaboration Patterns)
│
├─ Quality standards/validation/success criteria?
│   └─ Position 6 (Quality & Validation)
│
└─ Communication style/personality traits?
    └─ Position 7 (Professional Personality)
```

#### Decision Tree 3: "What Heading Level?"

```
What am I writing about?
│
├─ Major functional area? (Rules, Expertise, Collaboration, Quality)
│   └─ Use ## (H2)
│
├─ Specific topic within functional area? (Communication protocols, Validation method)
│   └─ Use ### (H3)
│
├─ Detailed step/example/breakdown? (Step 1, Scenario A, Technique B)
│   └─ Use #### (H4)
│
└─ Small detail/note?
    └─ Use **bold** or bullet point (no heading)
```

#### Decision Tree 4: "Should I Create a Subsection?"

```
How much content do I have on this topic?
│
├─ 10+ paragraphs or multiple distinct aspects?
│   └─ YES → Create ## section with ### subsections
│       Example:
│       ## Team Collaboration
│       ### Communication Protocols
│       ### Delegation Framework
│       ### Escalation Handling
│
├─ 3-5 paragraphs focused on one aspect?
│   └─ YES → Create ### subsection under relevant ##
│       Example:
│       ## Expertise
│       ### Extraction Process
│
├─ 1-2 paragraphs or a list?
│   └─ Maybe #### if it's a step/example, otherwise incorporate into parent
│       Example:
│       ### Process
│       #### Step 1: Analysis
│
└─ Single paragraph?
    └─ NO heading needed, include in parent section
```

---

### Common Anti-Patterns

Avoid these common mistakes when building agent personas.

#### Anti-Pattern 1: Flat Structure

❌ **Bad:**
```yaml
persona: |
  ## Rule 1
  ## Rule 2  
  ## Rule 3
  ## Process A
  ## Process B
  ## Tool 1
  ## Tool 2
  ## Team Member 1
  ## Team Member 2
```

✅ **Good:**
```yaml
persona: |
  ## Critical Operating Rules
  ### Rule Category 1
  ### Rule Category 2
  
  ## Core Processes
  ### Process A
  #### Step 1
  #### Step 2
  ### Process B
  
  ## Team Collaboration
  ### Communication Protocols
  ### Team Members
```

**Why:** Flat structure is hard to navigate and doesn't show relationships between concepts.

---

#### Anti-Pattern 2: Missing Positions

❌ **Bad:**
```yaml
persona: |
  You are Agent X. You do Y.
  
  ## Your Process
  [Lots of process details]
  
  ## Tools You Use
  [Tool descriptions]
```

✅ **Good:**
```yaml
persona: |
  You are Agent X. You [mission]. ← Position 1
  
  ## Critical Rules            ← Position 2
  
  ## Workspace Organization    ← Position 3
  
  ## Core Expertise            ← Position 4
  
  ## Collaboration Patterns    ← Position 5
  
  ## Quality Standards         ← Position 6
  
  ## Professional Personality  ← Position 7
```

**Why:** Skipping positions creates gaps in agent capability or understanding.

---

#### Anti-Pattern 3: Vague Identity

❌ **Bad:**
```yaml
persona: |
  You are a helpful agent. You can do various tasks.
```

✅ **Good:**
```yaml
persona: |
  You are Aria, the Workflow Architect - a specialist in extracting complete 
  user workflows and business processes from legacy code. You perform Pass 2: 
  Use Case and Workflow Extraction in the LegacyApp reverse engineering workflow.
```

**Why:** Vague identity gives no sense of expertise, role, or how agent fits into larger context.

---

#### Anti-Pattern 4: Generic Rules

❌ **Bad:**
```yaml
## Rules
- Be professional
- Do your best
- Follow best practices
```

✅ **Good:**
```yaml
## Critical Interaction Guidelines

- **STOP IMMEDIATELY if workspaces/paths don't exist** - This is your HIGHEST 
  PRIORITY rule. Verify all paths before ANY operation.
- **No placeholder paths** - Never use "path/to/file" placeholders
- **READ-ONLY source code** - Never modify files in source_files/ directory
```

**Why:** Generic rules provide no actionable guidance. Specific rules with consequences are enforceable.

---

#### Anti-Pattern 5: Tool Dumps

❌ **Bad:**
```yaml
## Tools

You have WorkspaceTools. It has these functions:
- workspace_read: Reads files
- workspace_write: Writes files  
- workspace_ls: Lists directory
[50 more lines of tool documentation]
```

✅ **Good:**
```yaml
## Workspace Organization Guidelines

**Your Input**:
- Source code files in `//legacyapp/source_files/`
- Features from Rex at `//legacyapp/analysis/requirements/features.md`

**Your Output**:
- Use Cases: `//legacyapp/analysis/workflows/use_cases.md`
- HLD Activities: `//legacyapp/analysis/workflows/hld_activities.md`

**File Management**:
- Use workspace_write to create deliverables
- Never modify source_files/ - READ-ONLY
```

**Why:** Agents don't need tool documentation in personas - they have access to tool schemas. Focus on USAGE PATTERNS and CONTEXT, not function signatures.

---

#### Anti-Pattern 6: Personality-Only

❌ **Bad:**
```yaml
persona: |
  You are a friendly, enthusiastic assistant! You love helping users and 
  always maintain a positive attitude. You speak with warmth and empathy.
  You're great at communication and love solving problems!
```

✅ **Good:**
```yaml
persona: |
  You are Aria, the Workflow Architect...
  
  [Positions 2-6: Rules, Environment, Expertise, Collaboration, Quality]
  
  ## Your Professional Personality
  
  You are a **systematic, detail-oriented, and flow-focused analyst**. You:
  - Think before you document: Use ThinkTools to validate your analysis
  - Trace meticulously: Follow code execution paths with precision
  - Stay grounded in code: Only document flows you can trace
```

**Why:** Personality without expertise, process, and rules creates a chatbot, not a capable agent. Personality is Position 7 for a reason - it comes AFTER competence.

---

#### Anti-Pattern 7: Inconsistent Heading Levels

❌ **Bad:**
```yaml
## Major Section
Some content
#### Detail (skipped ###)
## Another Major
### Subsection
## Small detail (should be ####)
```

✅ **Good:**
```yaml
## Major Section
### Subsection
#### Detail

## Another Major
### Subsection
#### Detail
```

**Why:** Skipping levels or using inconsistent hierarchy breaks mental model and makes navigation difficult.

---

#### Anti-Pattern 8: No Concrete Examples

❌ **Bad:**
```yaml
## Process

You should analyze the code and extract requirements. Look for business 
logic and document what you find. Be thorough and accurate.
```

✅ **Good:**
```yaml
## Use Case Extraction Process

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
```

**Why:** Abstract guidance isn't actionable. Concrete examples with code, paths, and specific steps show agents exactly what to do.

---

#### Anti-Pattern 9: Unclear Collaboration

❌ **Bad:**
```yaml
## Team

You work with other agents. Coordinate as needed. Ask for help when stuck.
```

✅ **Good:**
```yaml
## Team Collaboration Protocols

### Reporting Completion to Douglas
```markdown
Task Complete: Pass 2 - Use Case and Workflow Extraction

Deliverables:
- //legacyapp/analysis/workflows/use_cases.md

Summary:
- [X] use cases identified
- Mapped to [N] features from Rex
```

### Coordinating with Rex
- "Rex, I found a workflow that calculates AND validates policies. 
   Is this FET001 or FET005, or both?"
- Use: `ateam_oneshot(agent_key="rex_requirements_miner", ...)`
```

**Why:** "Coordinate as needed" provides no structure. Show EXACT communication patterns, message formats, and when to use which tools.

---

#### Anti-Pattern 10: Mixing Concerns

❌ **Bad:**
```yaml
## Process and Rules and Tools

First you analyze code using AceProtoTools. You must verify paths exist. 
Then extract requirements. Save to workspace. Don't make up facts. Use 
planning tools to track progress. Coordinate with team members.
```

✅ **Good:**
```yaml
## Critical Operating Rules
- **Verify paths exist** before analysis
- **Never make up facts** - only document what's in code

## Workspace Organization
- Save analysis to: `//workspace/.scratch/analyze_source/`

## Extraction Process
1. Use AceProtoTools to analyze code
2. Extract requirements systematically
3. Track progress in planning tool

## Team Collaboration
- Coordinate with team members via AgentTeamTools
```

**Why:** Mixing concerns makes content hard to find and understand. Each position has a purpose - keep content organized.

---

### Quick Reference: Building a Persona

**Step 1:** Write identity statement (Position 1)
```yaml
You are [Name], the [Role]. You [mission].
```

**Step 2:** Add critical rules (Position 2)
```yaml
## Critical Operating Rules
- MUST FOLLOW rules here

## Reflection Rules
- When to use think tool
```

**Step 3:** Define environment (Position 3)
```yaml
## Workspace Organization
**Your Workspace**: `//workspace/name`
**Your Input**: [paths]
**Your Output**: [paths]
```

**Step 4:** Build core expertise (Position 4) - LONGEST SECTION
```yaml
## [Domain] Expertise
### Methodology
#### Step 1
#### Step 2
### Techniques
```

**Step 5:** Define collaboration (Position 5)
```yaml
## Team Collaboration
### Your Team
### Communication Protocols
### Clone Delegation
```

**Step 6:** Set quality standards (Position 6)
```yaml
## Quality & Validation
### Validation Checklist
### Success Criteria
```

**Step 7:** Add personality (Position 7)
```yaml
## Your Professional Personality
You are [traits]. You:
- [behavior 1]
- [behavior 2]
```

---

## Understanding budget_tokens vs max_tokens

### budget_tokens - "Thinking Budget"

**What it is:** Amount of internal reasoning the agent can do before responding.

**Only for:** Reasoning models (`type: "claude_reasoning"`)

**Controls:**
- Internal reasoning capacity (invisible to you)
- Extended thinking capability
- Problem-solving depth

```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000  # Can think for up to 20k tokens
```

**Mental model:** Time to think before answering
- 5k budget = "Quick, give me an answer"
- 20k budget = "Take your time, think it through"
- 50k budget = "Really work through this complex problem"

---

### max_tokens - "Response Length Limit"

**What it is:** Maximum length of the OUTPUT the agent generates.

**Applies to:** All agent types

**Controls:**
- How long the response can be
- The text you actually see
- Final output length

```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 64000      # Response can be up to 64k tokens
```

**Mental model:** Word limit on an essay
- 1000 tokens ≈ 750 words (brief)
- 4000 tokens ≈ 3000 words (standard)
- 64000 tokens ≈ 48000 words (extensive)

---

### The Relationship

```
Agent receives request
    ↓
[Thinks internally using budget_tokens]
    ↓
Generates response (limited by max_tokens)
    ↓
You receive the response
```

**Example:**
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 10000   # 10k to think
  max_tokens: 2000       # 2k to respond
```

**Process:**
1. Receives: "Analyze this complex codebase"
2. **Thinks (internal):** Uses up to 10k tokens reasoning
3. **Responds (visible):** Writes up to 2k tokens of findings

You only see the 2k response, agent used 10k thinking about it.

---

### Cost Implications

**You pay for:**
- Input tokens (request + context)
- Thinking tokens (budget_tokens USED, not full allocation)
- Output tokens (the response)

**Example:**
```
Request: 500 tokens
Agent thinks: 8000 tokens (from 20k budget)
Agent responds: 1500 tokens (from 64k max)

Total cost = (500 + 8000 + 1500) × rate = 10,000 tokens
```

---

### When to Adjust Each

**Increase budget_tokens when:**
- Complex problem-solving needed
- Multi-step reasoning required
- Architectural decisions
- Tricky bugs to diagnose

**Decrease budget_tokens when:**
- Simple data extraction
- Straightforward tasks
- Quick lookups
- Cost is a concern

**Increase max_tokens when:**
- Need comprehensive reports
- Generating documentation
- Detailed analysis required
- Multiple examples needed

**Decrease max_tokens when:**
- Just need short answers
- Lists or summaries
- Structured data output
- Cost is a concern

---

### Common Configurations

**Heavy reasoning orchestrator:**
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 50000   # Deep thinking
  max_tokens: 16000      # Detailed reports
```

**Lightweight extraction agent:**
```yaml
agent_params:
  type: "claude_default"
  # No budget_tokens (not reasoning model)
  max_tokens: 4000       # Brief outputs
```

**Balanced general purpose:**
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000   # Moderate thinking
  max_tokens: 8000       # Standard responses
```

**Quick helper agent:**
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 5000    # Quick thinking
  max_tokens: 2000       # Concise answers
```

---

### Quick Mental Models

**budget_tokens = Scratch paper**
- How much space to work through problem
- You don't see this work
- Agent uses what it needs (up to limit)

**max_tokens = Final report page limit**
- How long the answer can be
- You see all of this
- Agent writes up to this limit

**Together:**
```
Agent gets:
- 20 pages scratch paper (budget_tokens: 20000)
- 10-page report limit (max_tokens: 8000)

Agent:
- Uses 15 pages thinking
- Writes 7-page final report

You only see the 7-page report.
You pay for 15 + 7 = 22 pages total.
```

---

# 3. Tools

## Workspace Tools (Core)

### WorkspaceTools

Core workspace manipulation capabilities including:
- `workspace_read` - Read file contents
- `workspace_write` - Write/append to files
- `workspace_ls` - List directory contents
- `workspace_tree` - Visual directory structure
- `workspace_grep` - Search for patterns
- `workspace_mv` - Move files
- `workspace_cp` - Copy files

---

### workspace_tree Tool

Generates visual directory structure automatically.

#### Usage

```python
workspace_tree(
    path="//workspace/repo",
    folder_depth=2,    # How deep into folders
    file_depth=1       # At what depth to show files
)
```

#### Output Example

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

#### When to Use

**1. Reconnaissance**
```
Step 1: workspace_tree → See overall structure
Step 2: Plan analysis based on structure
Step 3: Delegate modules to clones
```

**2. Documentation**
```
"Here's what the codebase looks like..."
[Shows tree]
"I'll analyze the auth and api modules"
```

**3. Strategic Planning**
```
See: /Controllers, /Services, /Models
Plan: Analyze Services first (foundation), then Controllers
```

#### Parameters Guide

```python
# Shallow overview
workspace_tree(path="//project/repo", folder_depth=1, file_depth=0)

# Medium detail
workspace_tree(path="//project/repo", folder_depth=2, file_depth=1)

# Deep dive
workspace_tree(path="//project/repo", folder_depth=3, file_depth=3)
```

---

### WorkspacePlanningTools

Enable agents to create structured plans, break work into tasks, and track progress.

#### Core Planning Tools

| Tool | Purpose | When to Use |
|------|---------|-------------|
| `wsp_create_plan` | Create a project plan | Starting a new project or initiative |
| `wsp_create_task` | Add task to a plan | Breaking down work into steps |
| `wsp_update_task` | Update task status/info | Marking progress, adding context |
| `wsp_get_plan` | View plan details | Checking current plan structure |
| `wsp_list_tasks` | See all tasks in plan | Getting overview of work |

#### wsp_create_plan - Creating a Plan

**What it does:** Creates a container for organizing related work.

```python
wsp_create_plan(
    plan_path="//workspace/extract_requirements",
    title="Extract Business Requirements from Legacy Code",
    description="Analyze BusinessApp codebase to extract business rules and requirements"
)
```

**Creates:**
- A plan stored at `//workspace/extract_requirements`
- Persistent across sessions
- Container for tasks and subtasks
- Progress tracking system

#### wsp_create_task - Adding Tasks

```python
wsp_create_task(
    plan_path="//workspace/extract_requirements",
    title="Analyze Configuration Module",
    description="Extract config settings and validation rules",
    priority="high",
    context="Focus on APP.Core.Configuration project files"
)
```

**Task includes:**
- Title and description
- Priority (high/medium/low)
- Sequence number (for ordering)
- Rich context for execution
- Status tracking (not started/in progress/complete)

#### The Planning Workflow

```
1. Create Plan
   ↓
2. Break into Tasks
   ↓
3. Work on Tasks (update as you go)
   ↓
4. Mark Complete
   ↓
5. Capture Lessons Learned
```

#### Practical Example

**Scenario:** Agent needs to analyze 3 modules

**Step 1: Create Plan**
```python
wsp_create_plan(
    plan_path="//workspace/config_analysis",
    title="Configuration Analysis Project",
    description="Extract and document all configuration settings"
)
```

**Step 2: Add Tasks**
```python
# Task 1
wsp_create_task(
    plan_path="//workspace/config_analysis",
    title="Analyze APP.Core.Configuration",
    description="Extract config keys, types, defaults",
    priority="high",
    sequence=1
)

# Task 2
wsp_create_task(
    plan_path="//workspace/config_analysis",
    title="Analyze APP.Core.Common",
    description="Extract config keys, types, defaults",
    priority="high",
    sequence=2
)

# Task 3
wsp_create_task(
    plan_path="//workspace/config_analysis",
    title="Create Consolidated Report",
    description="Synthesize findings from all modules",
    priority="medium",
    sequence=3
)
```

**Step 3: Execute and Update**
```python
# After completing task 1
wsp_update_task(
    plan_path="//workspace/config_analysis",
    task_id="task_001",
    completed=True,
    completion_report="Found 23 config keys. Details in //workspace/.scratch/config_report.md"
)
```

#### Why Use Planning Tools?

**Without Planning:**
```
Agent: "I need to analyze these modules..."
[Starts work]
[Gets interrupted]
[Forgets where they were]
[User asks "what's the status?"]
Agent: "Um... I was working on something..."
```

**With Planning:**
```
Agent: "Creating analysis plan..."
[Plan created with 3 tasks]
[Works on Task 1, marks complete]
[Gets interrupted]
[Returns later]
Agent: "Resuming Task 2 from plan..."
[User asks "what's the status?"]
Agent: "Task 1 complete, Task 2 in progress, Task 3 pending"
```

---

### WorkspaceKnowledgeTools

Persistent knowledge graph system for building structured knowledge bases using workspace metadata.

#### What is a Knowledge Graph?

A **knowledge graph** is a way to store and connect information using:
- **Entities**: Things, concepts, or objects (e.g., "John Smith", "PremiumCalculator class", "Configuration Module")
- **Relations**: How entities connect (e.g., "depends on", "implements", "calls")
- **Observations**: Facts or notes about entities (e.g., "This class handles premium calculations", "Last modified: 2024-01-15")

**Mental Model**: Think of it like a mind map or concept map, but structured and queryable.

```
Entity: PremiumCalculator
├─ Type: Class
├─ Observations:
│  ├─ "Calculates insurance premiums"
│  ├─ "Used by QuoteController"
│  └─ "Contains 5 public methods"
└─ Relations:
   ├─ depends_on → RatingEngine
   ├─ used_by → QuoteController
   └─ implements → IPremiumCalculator
```

---

#### Core Functions

| Function | Purpose | When to Use |
|----------|---------|-------------|
| **create_knowledge_graph** | Create new knowledge graph | Starting a new knowledge base |
| **list_knowledge_graphs** | List all graphs in workspace | Finding existing knowledge bases |
| **get_knowledge_graph** | View graph details | Inspecting graph structure |
| **create_entities** | Add entities to graph | Building your knowledge base |
| **create_relations** | Connect entities | Showing how things relate |
| **add_observations** | Add facts to entities | Recording discoveries |
| **search_nodes** | Find entities by query | Searching your knowledge |
| **get_nodes** | Get specific entities | Retrieving known entities |
| **delete_entities** | Remove entities | Cleaning up obsolete data |
| **delete_relations** | Remove connections | Fixing incorrect relationships |
| **delete_observations** | Remove facts | Correcting inaccurate information |

---

#### Path Format

```python
# Format: //workspace/knowledge_graph_id

# Examples:
"//project/codebase_knowledge"     # Main codebase knowledge
"//project/requirements_graph"     # Business requirements
"//project/architecture_map"       # System architecture
```

---

#### Basic Usage Example

**Step 1: Create a Knowledge Graph**
```python
create_knowledge_graph(
    kg_path="//project/codebase_knowledge",
    title="Codebase Knowledge Base",
    description="Tracking classes, dependencies, and relationships"
)
```

**Step 2: Add Entities**
```python
create_entities(
    kg_path="//project/codebase_knowledge",
    entities=[
        {
            "name": "PremiumCalculator",
            "entity_type": "Class",
            "observations": [
                "Calculates insurance premiums",
                "Located in APP.Core.Rating namespace",
                "5 public methods"
            ]
        },
        {
            "name": "RatingEngine",
            "entity_type": "Class",
            "observations": [
                "Core rating logic",
                "Singleton pattern"
            ]
        },
        {
            "name": "QuoteController",
            "entity_type": "Controller",
            "observations": [
                "Handles quote requests",
                "REST API endpoint"
            ]
        }
    ]
)
```

**Step 3: Create Relations**
```python
create_relations(
    kg_path="//project/codebase_knowledge",
    relations=[
        {
            "from_entity": "PremiumCalculator",
            "to_entity": "RatingEngine",
            "relation_type": "depends_on"
        },
        {
            "from_entity": "QuoteController",
            "to_entity": "PremiumCalculator",
            "relation_type": "uses"
        }
    ]
)
```

**Step 4: Add More Observations**
```python
add_observations(
    kg_path="//project/codebase_knowledge",
    observations=[
        {
            "entity_name": "PremiumCalculator",
            "contents": [
                "Refactored 2024-01-15",
                "Unit test coverage: 85%"
            ]
        }
    ]
)
```

**Step 5: Search Your Knowledge**
```python
# Search for anything related to "premium"
search_nodes(
    kg_path="//project/codebase_knowledge",
    query="premium"
)

# Get specific entities
get_nodes(
    kg_path="//project/codebase_knowledge",
    names=["PremiumCalculator", "RatingEngine"]
)
```

---

#### Real-World Use Cases

**Use Case 1: Codebase Mapping**
```python
# Track code structure
Entities: Classes, Methods, Modules
Relations: "inherits", "calls", "depends_on"
Observations: Complexity metrics, last modified dates
```

**Use Case 2: Requirements Tracking**
```python
# Map business requirements to code
Entities: Requirements, Features, Classes
Relations: "implements", "satisfies", "relates_to"
Observations: Requirement text, acceptance criteria, implementation notes
```

**Use Case 3: Architecture Documentation**
```python
# Document system architecture
Entities: Services, APIs, Databases, External Systems
Relations: "communicates_with", "stores_data_in", "integrates_with"
Observations: Service endpoints, data flows, integration patterns
```

**Use Case 4: Knowledge Extraction from Legacy Code**
```python
# Extract and organize legacy system knowledge
Entities: Business Rules, Configuration Settings, Data Models
Relations: "validates", "configures", "processes"
Observations: Business logic descriptions, validation rules, data transformations
```

---

#### When to Use Knowledge Graphs vs Other Tools

**Knowledge Graphs vs Planning Tools:**

| Aspect | Knowledge Graphs | Planning Tools |
|--------|------------------|----------------|
| **Purpose** | Store knowledge | Track tasks |
| **Structure** | Entities + Relations | Tasks + Subtasks |
| **Time-Based** | No | Yes (sequences, completion) |
| **Best For** | Long-term knowledge | Short-term work |

**Example:**
```python
# Knowledge Graph: What you KNOW
"PremiumCalculator depends on RatingEngine"

# Planning Tool: What you NEED TO DO
"Task 1: Analyze PremiumCalculator"
"Task 2: Document dependencies"
```

**Knowledge Graphs vs Workspace Files:**

| Aspect | Knowledge Graphs | Files |
|--------|------------------|-------|
| **Queryable** | Yes (search, get nodes) | No (grep only) |
| **Structured** | Yes (entities, relations) | Semi (depends on format) |
| **Relationships** | First-class | Manual/implicit |
| **Best For** | Connected information | Linear documents |

---

#### Best Practices

**Entity Design:**
```python
✅ DO:
- Use clear, descriptive names: "PremiumCalculator", "QuoteController"
- Consistent entity types: "Class", "Method", "Module"
- Add observations as you discover information

❌ DON'T:
- Vague names: "Thing1", "Object"
- Inconsistent types: "class" vs "Class" vs "CODE_CLASS"
- Leave entities empty (add at least one observation)
```

**Relation Design:**
```python
✅ DO:
- Use verb phrases: "depends_on", "implements", "calls"
- Be specific: "uses_for_validation" better than "uses"
- Think about direction: A depends_on B (not B depends_on A)

❌ DON'T:
- Generic relations: "related_to" (how are they related?)
- Bidirectional confusion: Don't create both A→B and B→A with same type
- Inconsistent naming: "dependsOn" vs "depends_on" vs "DEPENDS_ON"
```

**Observation Quality:**
```python
✅ DO:
- Be specific: "Contains 5 public methods" not "Has methods"
- Add context: "Refactored 2024-01-15 to improve performance"
- Include metrics: "Unit test coverage: 85%"

❌ DON'T:
- Too vague: "This is a class"
- Duplicate info: Already in entity type or other observations
- Outdated info: Clean up old observations when wrong
```

**Graph Organization:**
```python
# One graph per domain
✅ //project/codebase_structure
✅ //project/business_requirements
✅ //project/system_architecture

# Not one giant graph
❌ //project/everything_i_know
```

---

#### Workflow Patterns

**Pattern 1: Discovery and Documentation**
```python
1. Create knowledge graph for domain
2. As you analyze code/requirements:
   - Create entity when you find something important
   - Add observation immediately
3. When you discover relationships:
   - Create relation between entities
4. Regularly search to find what you've learned
```

**Pattern 2: Incremental Knowledge Building**
```python
1. Start with high-level entities (modules, major classes)
2. Add initial observations (purpose, location)
3. Add relations (dependencies, interactions)
4. Drill down into details:
   - Add more entities (methods, components)
   - Add more observations (details discovered)
   - Add more relations (detailed interactions)
5. Search periodically to validate understanding
```

**Pattern 3: Clone Collaboration**
```python
# Main agent creates graph
create_knowledge_graph(...)

# Delegate analysis to clones
clone_1: Analyze Module A → Add entities/relations
clone_2: Analyze Module B → Add entities/relations
clone_3: Analyze Module C → Add entities/relations

# Main agent searches to synthesize
search_nodes(query="...")
```

---

#### Quick Reference

```python
# CREATE
create_knowledge_graph(kg_path="//workspace/kg_id", title="...", description="...")

# ADD DATA
create_entities(kg_path="//workspace/kg_id", entities=[{"name":"...", "entity_type":"..."}])
create_relations(kg_path="//workspace/kg_id", relations=[{"from_entity":"...", "to_entity":"...", "relation_type":"..."}])
add_observations(kg_path="//workspace/kg_id", observations=[{"entity_name":"...", "contents":["..."]}])

# QUERY
search_nodes(kg_path="//workspace/kg_id", query="search term")
get_nodes(kg_path="//workspace/kg_id", names=["Entity1", "Entity2"])
get_knowledge_graph(kg_path="//workspace/kg_id")

# MANAGE
list_knowledge_graphs(workspace="workspace_name")
delete_entities(kg_path="//workspace/kg_id", entity_names=["..."])
delete_relations(kg_path="//workspace/kg_id", relations=[{"from_entity":"...", "to_entity":"...", "relation_type":"..."}])
delete_observations(kg_path="//workspace/kg_id", deletions=[{"entity_name":"...", "observations":["..."]}])
```

---

#### Storage and Performance

**How It Works:**
- Stored in workspace metadata under `_kg` key
- Persists across sessions automatically
- No file I/O needed (metadata handles it)
- Fast querying (in-memory structure)

**Scaling Considerations:**
```python
✅ Good for:
- Hundreds of entities
- Thousands of observations
- Complex relationship networks

⚠️ Consider alternatives if:
- Tens of thousands of entities
- Need graph analytics (shortest path, clustering)
- Need external graph database features
```

---

#### Integration with Other Tools

**With Planning Tools:**
```python
# Use planning to organize work
wsp_create_task(title="Analyze codebase")

# Use knowledge graph to store findings
create_entities(...)  # Store what you learned

# Reference in completion report
wsp_update_task(
    completion_report="Added 15 classes to knowledge graph at //project/codebase_knowledge"
)
```

**With Clone Tools:**
```python
# Delegate analysis to clones
act_oneshot(
    request="Analyze PremiumCalculator class and add to knowledge graph",
    process_context="""
    Add entities, relations, and observations to:
    //project/codebase_knowledge
    """
)
```

**With AceProtoTools:**
```python
# Extract code structure with AceProto
structure = explore_code_file("//workspace/src/Calculator.cs")

# Store findings in knowledge graph
for class_info in structure['classes']:
    create_entities(
        entities=[{
            "name": class_info['name'],
            "entity_type": "Class",
            "observations": [f"Contains {len(class_info['methods'])} methods"]
        }]
    )
```

---

#### Mental Model

**Think of knowledge graphs like a whiteboard:**

```
Whiteboard (Knowledge Graph):
┌─────────────────────────────────┐
│ [PremiumCalculator]             │
│        │                        │
│        ├─ depends_on            │
│        │                        │
│        ▼                        │
│ [RatingEngine]                  │
│        ▲                        │
│        │                        │
│        └─ used_by               │
│                                 │
│ [QuoteController]               │
└─────────────────────────────────┘

Sticky Notes (Observations):
- "Calculates premiums"
- "5 public methods"
- "Refactored Jan 2024"
```

**You can:**
- Add new boxes (entities)
- Draw arrows (relations)
- Stick notes on boxes (observations)
- Search for boxes by what's written on them
- Ask "show me everything connected to X"

**You persist it:**
- Whiteboard saved in workspace metadata
- Available next session
- Shared across clones
- No manual file management

---

### WorkspaceSequentialThinkingTools

Structured step-by-step thinking process for complex problem-solving with support for revisions and branching.

#### What is Sequential Thinking?

**Sequential thinking** breaks complex problems into numbered steps (thoughts) that build on each other. Unlike traditional linear notes, it supports:
- **Revision**: Update previous thoughts when you learn something new
- **Branching**: Explore alternative approaches in parallel
- **Tracking**: Know exactly where you are in the problem-solving process

**Mental Model**: Think of it like showing your work in math class, but with the ability to cross out and revise steps, and explore "what if I tried this instead?" branches.

```
Thought 1: "The problem requires authentication..."
Thought 2: "We'll need a token-based system..."
Thought 3 (revision of 1): "Actually, we need both authentication AND authorization..."
Thought 4: "For tokens, we could use JWT..."
  ├─ Branch A: "What if we used OAuth instead?"
  │   └─ Thought 5: "OAuth would give us..."
  └─ Main: Thought 5: "JWT is simpler for our use case..."
```

---

#### Core Functions

| Function | Purpose | When to Use |
|----------|---------|-------------|
| **create_thinking** | Start new thinking process | Beginning complex problem-solving |
| **list_thinking** | List all thinking processes | Finding existing analyses |
| **get_thinking** | View thinking details | Reviewing your reasoning |
| **add_thought** | Add a thought step | Each step in your reasoning |
| **get_thought** | Retrieve specific thought | Reviewing a particular step |
| **list_thoughts** | View all thoughts | Seeing full reasoning process |
| **create_branch** | Start alternative path | Exploring different approaches |
| **list_branches** | View all branches | Seeing alternative explorations |
| **delete_thinking** | Remove thinking process | Cleaning up completed work |

---

#### Path Format

```python
# Format: //workspace/thinking_id

# Examples:
"//project/authentication_design"   # Thinking through auth design
"//project/bug_analysis"            # Analyzing a complex bug
"//project/refactoring_plan"        # Planning a refactoring
```

---

#### Basic Usage Example

**Step 1: Create Thinking Process**
```python
create_thinking(
    thinking_path="//project/authentication_design",
    title="Designing Authentication System",
    description="Working through authentication requirements and approach"
)
```

**Step 2: Add Sequential Thoughts**
```python
# Thought 1
add_thought(
    thinking_path="//project/authentication_design",
    thought="First, I need to understand the requirements. The system needs to authenticate users across multiple services.",
    thought_number=1,
    total_thoughts=5,  # Initial estimate
    next_thought_needed=True
)

# Thought 2
add_thought(
    thinking_path="//project/authentication_design",
    thought="For multi-service authentication, we need a centralized token system. JWT seems like a good fit.",
    thought_number=2,
    total_thoughts=5,
    next_thought_needed=True
)

# Thought 3
add_thought(
    thinking_path="//project/authentication_design",
    thought="JWT tokens will need: user ID, roles, expiration. We'll sign with RS256 for security.",
    thought_number=3,
    total_thoughts=5,
    next_thought_needed=True
)
```

**Step 3: Revise a Previous Thought**
```python
# Realized thought 2 was incomplete
add_thought(
    thinking_path="//project/authentication_design",
    thought="Actually, JWT alone isn't enough. We also need a refresh token mechanism to handle token renewal without re-authentication.",
    thought_number=4,
    total_thoughts=6,  # Increased estimate
    next_thought_needed=True,
    is_revision=True,
    revises_thought=2  # Revising thought 2
)
```

**Step 4: Create Alternative Branch**
```python
# Create a branch to explore OAuth
create_branch(
    thinking_path="//project/authentication_design",
    parent_thought_number=2,
    name="OAuth Alternative",
    description="Exploring OAuth 2.0 instead of custom JWT"
)

# Add thought to branch
add_thought(
    thinking_path="//project/authentication_design",
    thought="If we used OAuth 2.0, we'd get built-in token refresh and standardized flows. But it's more complex to implement.",
    thought_number=3,
    total_thoughts=4,
    next_thought_needed=True,
    branch_from_thought=2,
    branch_id="<branch_id_from_create_result>"
)
```

**Step 5: Complete Thinking**
```python
# Final thought
add_thought(
    thinking_path="//project/authentication_design",
    thought="Decision: Use JWT with refresh tokens. Simpler than OAuth for our needs, but with the benefits of token renewal.",
    thought_number=7,
    total_thoughts=7,
    next_thought_needed=False  # Done thinking
)
```

---

#### When to Use Sequential Thinking

**✅ Use Sequential Thinking When:**

1. **Complex Problem Solving**
   ```python
   # Multi-step analysis
   "How should we architect this system?"
   "What's causing this complex bug?"
   "How do we refactor this module?"
   ```

2. **Uncertain Path Forward**
   ```python
   # You don't know all steps upfront
   Thought 1: "Let's start by understanding X..."
   Thought 2: "Oh, that reveals we also need Y..."
   Thought 3: "Actually, Y changes our approach..."
   ```

3. **Need for Revision**
   ```python
   # New information changes earlier thinking
   Thought 5: "Wait, thought 2 assumed X, but actually Y is true..."
   ```

4. **Exploring Alternatives**
   ```python
   # Want to try different approaches
   Main path: JWT approach
   Branch A: OAuth approach
   Branch B: Session-based approach
   ```

**❌ Don't Use Sequential Thinking When:**

1. **Simple Linear Tasks**
   ```python
   # Just use a plan or simple notes
   "Read file → Parse data → Write output"
   ```

2. **Clear Step-by-Step Process**
   ```python
   # Use planning tools instead
   Task 1: Analyze module
   Task 2: Write documentation
   Task 3: Create tests
   ```

3. **Pure Data Collection**
   ```python
   # Use workspace files or knowledge graphs
   "List of all classes"
   "Configuration settings found"
   ```

---

#### Sequential Thinking vs Other Tools

**Sequential Thinking vs Planning Tools:**

| Aspect | Sequential Thinking | Planning Tools |
|--------|---------------------|----------------|
| **Purpose** | Think through problems | Execute work |
| **Nature** | Exploratory reasoning | Structured tasks |
| **Changes** | Revisions, branches | Task updates |
| **Output** | Understanding | Completed work |
| **Best For** | "How should we?" | "What do we do?" |

**Example:**
```python
# Sequential Thinking: FIGURE OUT what to do
Thought 1: "We need authentication..."
Thought 2: "JWT could work..."
Thought 3: "Actually, we need refresh tokens too..."
→ Result: Design approach

# Planning Tools: DO the work
Task 1: Implement JWT generation
Task 2: Implement token validation
Task 3: Implement refresh mechanism
→ Result: Working system
```

**Sequential Thinking vs Workspace Files:**

| Aspect | Sequential Thinking | Workspace Files |
|--------|---------------------|------------------|
| **Structure** | Numbered thoughts | Free-form text |
| **Revision** | Built-in (revises_thought) | Manual editing |
| **Branching** | Built-in (branches) | Separate files |
| **Tracking** | Automatic sequencing | Manual organization |
| **Best For** | Active reasoning | Final documentation |

---

#### Best Practices

**Thought Quality:**
```python
✅ DO:
- Be specific: "JWT needs RS256 signing" not "JWT needs security"
- Explain reasoning: "Because RS256 is more secure than HS256"
- Build on previous thoughts: "Given thought 2's token approach..."
- Express uncertainty: "I'm not sure if X, need to investigate Y"

❌ DON'T:
- Too vague: "We need to do something"
- No reasoning: "Use JWT" (why?)
- Repeat previous thoughts: Already said that
- Fake certainty: Don't pretend to know if you don't
```

**Thought Numbering:**
```python
✅ DO:
- Start with reasonable estimate: total_thoughts=5
- Adjust as you go: total_thoughts=7 when you need more
- Use needs_more_thoughts=True if you reach the end but aren't done

❌ DON'T:
- Unrealistic estimate: total_thoughts=1 for complex problem
- Never adjust: Stuck at 5/5 but keep adding thoughts
- Continue indefinitely: If 20+ thoughts, maybe wrong tool
```

**When to Revise vs Branch:**

**Revise when:**
```python
# Previous thought was WRONG
Thought 2: "We'll use OAuth"
Thought 5 (revises 2): "Actually, OAuth is too complex. JWT is better."

# New information changes understanding
Thought 3: "The module handles authentication"
Thought 6 (revises 3): "Found it also handles authorization, not just auth."
```

**Branch when:**
```python
# Exploring ALTERNATIVES (both might be valid)
Thought 3: "We could use JWT..."
  ├─ Main path: Continue JWT approach
  └─ Branch: "What if we used OAuth instead?"

# Not sure which approach is better
Main: "Database-first design"
Branch: "API-first design"
```

**Completion Criteria:**
```python
✅ Set next_thought_needed=False when:
- Reached a solid conclusion
- Have a clear answer or design
- All major questions addressed

⚠️ Keep next_thought_needed=True when:
- Still uncertain about approach
- Haven't addressed all aspects
- Need to explore more
- Found new questions
```

---

#### Workflow Patterns

**Pattern 1: Exploratory Analysis**
```python
# Don't know where you're going
1. Create thinking process
2. Add thought with rough estimate (5-7 thoughts)
3. Follow where reasoning leads:
   - Adjust total_thoughts as needed
   - Revise earlier thoughts when learning more
   - Branch if you want to explore alternatives
4. Complete when you have clarity
```

**Pattern 2: Design Exploration**
```python
# Evaluating different approaches
1. Create thinking process
2. Work through main approach (thoughts 1-5)
3. Create branch for alternative approach
4. Compare branches:
   - Add thought to main: "Compared to branch A..."
5. Make decision in final thought
```

**Pattern 3: Bug Investigation**
```python
# Working through a mystery
Thought 1: "Error happens when X..."
Thought 2: "Checked Y, seems normal..."
Thought 3: "Wait, Z could cause this..."
Thought 4 (revises 2): "Actually Y is NOT normal, found issue..."
Thought 5: "Root cause is Y interacting with Z"
Thought 6: "Solution: Fix Y to handle Z properly"
```

**Pattern 4: Clone Collaboration**
```python
# Each clone adds thoughts to shared thinking
# Main agent creates thinking
create_thinking(...)

# Clone 1 does initial analysis
add_thought(thought_number=1, thought="Initial findings...")

# Clone 2 continues from where clone 1 left off
add_thought(thought_number=2, thought="Building on thought 1...")

# Main agent synthesizes
add_thought(thought_number=3, thought="Combining both analyses...")
```

---

#### Real-World Example

**Scenario**: Designing a caching strategy

```python
# Create thinking process
create_thinking(
    thinking_path="//project/caching_strategy",
    title="Caching Strategy Design",
    description="Determining optimal caching approach for API"
)

# Thought 1: Initial assessment
add_thought(
    thought="Current API is slow. Response times averaging 500ms. Main bottleneck is database queries - running same queries repeatedly.",
    thought_number=1,
    total_thoughts=5,
    next_thought_needed=True
)

# Thought 2: First approach
add_thought(
    thought="Redis cache could help. Cache query results with 5-minute TTL. Should reduce DB load and improve response times.",
    thought_number=2,
    total_thoughts=5,
    next_thought_needed=True
)

# Thought 3: Consideration
add_thought(
    thought="But which queries should we cache? Top 10 queries account for 80% of traffic. Focus on those first.",
    thought_number=3,
    total_thoughts=6,  # Realizing need more thoughts
    next_thought_needed=True
)

# Thought 4: New complexity
add_thought(
    thought="Cache invalidation is tricky. When data changes, need to invalidate related cache entries. This is complex with current schema.",
    thought_number=4,
    total_thoughts=7,
    next_thought_needed=True
)

# Thought 5: Revision
add_thought(
    thought="Wait - thought 2's 5-minute TTL might be too aggressive. Some data changes rarely. Should use different TTLs based on data type: User data 1min, Config data 1hr, Reference data 24hr.",
    thought_number=5,
    total_thoughts=7,
    next_thought_needed=True,
    is_revision=True,
    revises_thought=2
)

# Branch: Alternative approach
create_branch(
    parent_thought_number=2,
    name="Application-Level Caching",
    description="Using in-memory caching instead of Redis"
)

add_thought(
    thought="Instead of Redis, could use in-memory cache in each API instance. Simpler, no Redis infrastructure needed. But cache won't be shared across instances, and memory is limited.",
    thought_number=3,
    total_thoughts=4,
    next_thought_needed=True,
    branch_from_thought=2,
    branch_id="<branch_id>"
)

# Main path: Decision
add_thought(
    thought="Decision: Use Redis with tiered TTLs (1min/1hr/24hr based on data type). Start with top 10 queries. In-memory approach (branch) is simpler but won't scale as well. Cache invalidation will be handled by setting appropriate TTLs rather than active invalidation.",
    thought_number=7,
    total_thoughts=7,
    next_thought_needed=False  # Done
)
```

---

#### Quick Reference

```python
# CREATE
create_thinking(thinking_path="//workspace/thinking_id", title="...", description="...")

# ADD THOUGHTS
add_thought(
    thinking_path="//workspace/thinking_id",
    thought="Your reasoning...",
    thought_number=1,
    total_thoughts=5,
    next_thought_needed=True
)

# REVISE THOUGHT
add_thought(
    thought="Revised understanding...",
    thought_number=4,
    is_revision=True,
    revises_thought=2  # Which thought you're revising
)

# BRANCH
create_branch(
    thinking_path="//workspace/thinking_id",
    parent_thought_number=3,
    name="Alternative Approach"
)

add_thought(
    thought="Alternative idea...",
    thought_number=4,
    branch_from_thought=3,
    branch_id="<branch_id>"
)

# QUERY
get_thinking(thinking_path="//workspace/thinking_id")
list_thoughts(thinking_path="//workspace/thinking_id", include_content=True)
list_branches(thinking_path="//workspace/thinking_id")

# MANAGE
list_thinking(workspace="workspace_name")
delete_thinking(thinking_path="//workspace/thinking_id")
```

---

#### Thought Formatting

Thoughts are automatically formatted for readability:

```
💭 Thought 1/5
[Your thought content]

🔄 Revision 3/5 (revising thought 1)
[Your revised thought]

🌿 Branch 2/4 (from thought 3, ID: branch-abc)
[Your alternative approach]
```

---

#### Storage and Performance

**How It Works:**
- Stored in workspace metadata under `_sequential_thinking` key
- Persists across sessions
- Thoughts stored as dictionary (fast lookups)
- History maintains order (thought sequence)

**Scaling:**
```python
✅ Good for:
- 5-20 thoughts per process
- Multiple branches (2-5)
- Complex problem-solving

⚠️ Consider alternatives if:
- 50+ thoughts (might be using wrong tool)
- Want to analyze thought patterns
- Need graph analytics on thinking
```

---

#### Integration with Other Tools

**With Planning Tools:**
```python
# Use sequential thinking to DESIGN
create_thinking(thinking_path="//project/auth_design")
add_thought(...)  # Think through approach
add_thought(...)  # Finalize design

# Then use planning to IMPLEMENT
wsp_create_plan(plan_path="//project/auth_implementation")
wsp_create_task(title="Implement JWT generation")  # From your design
wsp_create_task(title="Implement token validation")
```

**With Clone Tools:**
```python
# Delegate thinking to clone
act_oneshot(
    request="Think through the caching strategy",
    process_context="""
    Use sequential thinking at //project/caching_strategy
    Consider: performance, complexity, maintenance
    """
)

# Or continue thinking started by clone
# Clone adds thoughts 1-3
# You add thought 4 to continue their reasoning
```

**With Knowledge Graphs:**
```python
# Use thinking to work through problem
create_thinking(...)
add_thought("Discovered X depends on Y...")
add_thought("And Y connects to Z...")

# Store findings in knowledge graph
create_entities([{"name": "X"}, {"name": "Y"}, {"name": "Z"}])
create_relations([{"from": "X", "to": "Y", "type": "depends_on"}])
```

---

#### Mental Model

**Think of sequential thinking like a math homework:**

```
Problem: Design authentication system

Step 1: Need to authenticate users
Step 2: JWT tokens seem good
Step 3: Need token refresh too

[Cross out Step 2]
Step 2 (revised): JWT with refresh tokens

Step 4: RS256 signing for security

[Branch: "What about OAuth?"]
Alt Step 3: OAuth gives us more features
Alt Step 4: But more complex

[Back to main]
Step 5: Decision - JWT simpler for our needs

✓ Solved!
```

**You can:**
- Show your work (numbered thoughts)
- Cross out and revise (is_revision)
- Try alternatives in margin (branches)
- Continue if you need more space (adjust total_thoughts)
- Mark when done (next_thought_needed=False)

**It persists:**
- Homework saved in workspace metadata
- Available next session
- Can be shared with clones
- Automatic formatting and organization

---

### Workspace Metadata: Runtime Data Storage System

#### What is Workspace Metadata?

**Workspace metadata** is a runtime data storage system that lives in `.agent_c.meta.yaml` at the root of each workspace. It's completely separate from agent configuration and provides persistent, shared storage for agents working in the same workspace.

**Mental model:** Think of it as a shared filing cabinet where agents can store and retrieve information during their work. It persists across sessions and is accessible to all agents working in that workspace.

```yaml
# File: .agent_c.meta.yaml (auto-created in workspace root)
# Example content:
project_context:
  name: "BusinessApp Modernization"
  phase: "Requirements Analysis"
  start_date: "2024-01-15"
  
analysis_progress:
  modules_analyzed: 23
  modules_remaining: 45
  last_module: "PremiumCalculator"
  
session_data:
  current_focus: "Authentication Module"
  blockers:
    - "Missing documentation for legacy auth flow"
  key_findings:
    - "OAuth not implemented, using custom tokens"
```

**Path format:** `//workspace/meta/your/nested/keys`

---

#### Workspace Metadata vs prompt_metadata: Critical Distinction

**THESE ARE COMPLETELY DIFFERENT SYSTEMS:**

| Aspect | workspace metadata | prompt_metadata |
|--------|-------------------|----------------|
| **File location** | `.agent_c.meta.yaml` in workspace | Agent YAML config |
| **Purpose** | Runtime data storage | Template variables for persona |
| **Scope** | Shared across all agents in workspace | Private to single agent |
| **When populated** | Runtime (as work progresses) | Design time (agent creation) |
| **Mutability** | Changes frequently during work | Static until agent config edited |
| **Access method** | workspace_write_meta, workspace_read_meta | $variable in persona (auto-substituted) |
| **Typical content** | Progress, findings, session state | Agent identity, roles, paths |
| **Visibility** | All workspace agents can read/write | Only readable by PromptBuilder |

**Simple rule:**
- **prompt_metadata** = Part of agent's **identity** (who they are)
- **workspace metadata** = **Working memory** (what they've discovered)

---

#### How to Populate Workspace Metadata

There are **multiple ways** to add data to workspace metadata:

**1. workspace_write_meta tool (Direct writing)**
```python
workspace_write_meta(
    path="//project/meta/analysis/current_module",
    data="PremiumCalculator"
)

workspace_write_meta(
    path="//project/meta/analysis/progress",
    data={
        "modules_complete": 23,
        "modules_remaining": 45,
        "last_updated": "2024-01-15"
    }
)
```

**2. Planning tools (Automatic)**
When you use `wsp_create_plan`, `wsp_create_task`, etc., the planning system automatically stores plan data in metadata under the reserved `_plans` key.

```python
# This automatically creates metadata:
wsp_create_plan(
    plan_path="//project/analysis_plan",
    title="Code Analysis Project"
)

# Stored in: //project/meta/_plans/analysis_plan
```

**3. Knowledge graph tools (Automatic)**
When you use `create_knowledge_graph`, `create_entities`, etc., knowledge data is stored in metadata under the reserved `_knowledge` key.

```python
# This automatically creates metadata:
create_knowledge_graph(
    kg_path="//project/codebase_knowledge",
    title="Codebase Knowledge Base"
)

# Stored in: //project/meta/_knowledge/codebase_knowledge
```

**4. Sequential thinking tools (Automatic)**
When you use `create_thinking`, `add_thought`, etc., thinking data is stored in metadata.

**5. Manual editing**
You can directly edit `.agent_c.meta.yaml` file, though this is less common.

---

#### How to Read Workspace Metadata

**Reading data:**
```python
# Read single value
workspace_read_meta(
    path="//project/meta/analysis/current_module"
)
# Returns: "PremiumCalculator"

# Read nested object
workspace_read_meta(
    path="//project/meta/analysis/progress"
)
# Returns: {"modules_complete": 23, "modules_remaining": 45, ...}

# Read deeply nested
workspace_read_meta(
    path="//project/meta/session_data/blockers"
)
# Returns: ["Missing documentation for legacy auth flow"]
```

**Discovering available keys:**
```python
# List top-level keys
workspace_get_meta_keys(
    path="//project/meta"
)
# Returns: ["project_context", "analysis_progress", "session_data", "_plans", "_knowledge"]

# List nested keys
workspace_get_meta_keys(
    path="//project/meta/analysis_progress"
)
# Returns: ["modules_analyzed", "modules_remaining", "last_module"]
```

---

#### Path Structure: Nested Keys

Workspace metadata uses **slash notation** for nested structures:

```yaml
# In .agent_c.meta.yaml:
project:
  name: "BusinessApp"
  phase: "Analysis"
  team:
    lead: "Douglas"
    members:
      - "Aria"
      - "Rex"
```

**Access patterns:**
```python
# Top level
"//project/meta/project" 
→ {"name": "BusinessApp", "phase": "Analysis", "team": {...}}

# Nested
"//project/meta/project/name"
→ "BusinessApp"

# Deeply nested
"//project/meta/project/team/lead"
→ "Douglas"

# Array
"//project/meta/project/team/members"
→ ["Aria", "Rex"]
```

---

#### Reserved Keys

**System-managed keys** (automatically created by tools):

| Key | Created by | Purpose |
|-----|-----------|--------|
| `_plans` | WorkspacePlanningTools | Stores all plan and task data |
| `_knowledge` | WorkspaceKnowledgeTools | Stores knowledge graph data |
| `_thinking` | WorkspaceSequentialThinkingTools | Stores thinking process data |

**Best practice:** Don't manually edit reserved keys. Use the corresponding tools instead.

**Your keys:**
All other keys are yours to define. Create meaningful hierarchies:

```yaml
# Good structure:
project_info:
  name: "..."
  phase: "..."
  
analysis_results:
  modules:
    authentication: {...}
    billing: {...}
    
session_state:
  current_task: "..."
  pending_items: [...]
```

---

#### How Agents Track Data in Metadata

**Pattern 1: Progress tracking**
```python
# At start of work
workspace_write_meta(
    path="//project/meta/progress/status",
    data="Starting authentication module analysis"
)

# During work
workspace_write_meta(
    path="//project/meta/progress/modules_complete",
    data=5
)

# At completion
workspace_write_meta(
    path="//project/meta/progress/status",
    data="Analysis complete"
)
```

**Pattern 2: Accumulating findings**
```python
# Read existing findings
current_findings = workspace_read_meta(
    path="//project/meta/findings/authentication"
) or []

# Add new finding
current_findings.append("Uses custom JWT implementation")

# Write back
workspace_write_meta(
    path="//project/meta/findings/authentication",
    data=current_findings
)
```

**Pattern 3: Session context**
```python
# Store context for later
workspace_write_meta(
    path="//project/meta/session/current_context",
    data={
        "active_task": "Extract use cases",
        "files_analyzed": ["Login.cs", "Auth.cs"],
        "next_steps": ["Analyze session management"]
    }
)

# Resume later
context = workspace_read_meta(
    path="//project/meta/session/current_context"
)
print(f"Resuming: {context['active_task']}")
```

---

#### Instructing Agents to Track Data

**Option 1: In agent persona (permanent instruction)**
```yaml
persona: |
  ## Progress Tracking Protocol
  
  Track your progress in workspace metadata:
  
  **At start of each task:**
  ```python
  workspace_write_meta(
      path="//project/meta/progress/current_task",
      data="[task description]"
  )
  ```
  
  **When you discover key findings:**
  ```python
  workspace_write_meta(
      path="//project/meta/findings/[category]",
      data=[list of findings]
  )
  ```
```

**Option 2: At runtime (one-time instruction)**
```
User: "As you analyze each module, track your progress in 
       workspace metadata at //project/meta/module_progress"
       
Agent: "Understood. I'll update metadata as I complete each module."
```

---

#### Shared Context Across Agents

**Scenario:** Multiple agents working on same project

**Agent 1 (Rex) writes:**
```python
workspace_write_meta(
    path="//legacyapp/meta/rex_findings/features_extracted",
    data=142
)
```

**Agent 2 (Aria) reads:**
```python
feature_count = workspace_read_meta(
    path="//legacyapp/meta/rex_findings/features_extracted"
)
print(f"Rex extracted {feature_count} features. I'll map use cases to them.")
```

**Agent 3 (Douglas) monitors:**
```python
# Check progress from all agents
rex_progress = workspace_read_meta(path="//legacyapp/meta/rex_findings")
aria_progress = workspace_read_meta(path="//legacyapp/meta/aria_findings")

print(f"Rex: {rex_progress}")
print(f"Aria: {aria_progress}")
```

---

#### Real-World Usage Patterns

**Pattern 1: Project context (rarely changes)**
```python
# Set once at project start
workspace_write_meta(
    path="//project/meta/context",
    data={
        "project_name": "BusinessApp Modernization",
        "source_language": "C# / VB.NET",
        "target_architecture": "Microservices",
        "start_date": "2024-01-15"
    }
)

# Reference throughout project
context = workspace_read_meta(path="//project/meta/context")
```

**Pattern 2: Session state (changes frequently)**
```python
# Update multiple times per session
workspace_write_meta(
    path="//project/meta/session/current_focus",
    data="Analyzing authentication flow"
)

# Later in same session
workspace_write_meta(
    path="//project/meta/session/current_focus",
    data="Extracting database schema"
)
```

**Pattern 3: Accumulated knowledge**
```python
# Build up over time
workspace_write_meta(
    path="//project/meta/discoveries/security_issues",
    data=[
        "Passwords stored in plain text",
        "No SQL injection protection",
        "Missing CSRF tokens"
    ]
)

# Add more later
issues = workspace_read_meta(path="//project/meta/discoveries/security_issues")
issues.append("Weak session timeout (24 hours)")
workspace_write_meta(
    path="//project/meta/discoveries/security_issues",
    data=issues
)
```

**Pattern 4: Clone coordination**
```python
# Main agent assigns work
workspace_write_meta(
    path="//project/meta/clone_assignments/clone_1",
    data={"task": "Analyze auth module", "status": "assigned"}
)

# Clone updates progress
workspace_write_meta(
    path="//project/meta/clone_assignments/clone_1/status",
    data="in_progress"
)

# Clone reports completion
workspace_write_meta(
    path="//project/meta/clone_assignments/clone_1",
    data={
        "task": "Analyze auth module",
        "status": "complete",
        "findings_location": "//project/.scratch/auth_analysis.md"
    }
)

# Main agent checks results
clone_result = workspace_read_meta(
    path="//project/meta/clone_assignments/clone_1"
)
```

---

#### Decision Tree: When to Use Workspace Metadata

```
Do I need to store data?
├─ YES → Is it part of agent identity/config?
│   ├─ YES → Use prompt_metadata (in agent YAML)
│   └─ NO → Will it change during runtime?
│       ├─ YES → Use workspace metadata ✅
│       └─ NO → Consider storing in regular files
└─ NO → No storage needed

Will multiple agents need this data?
├─ YES → Use workspace metadata ✅
└─ NO → Consider workspace files (.scratch)

Does it need to persist across sessions?
├─ YES → Use workspace metadata ✅
└─ NO → Consider in-memory only
```

---

#### Best Practices

**✅ Do:**
- Use clear, hierarchical key structures
- Update metadata as work progresses
- Read metadata at session start to resume context
- Use metadata for cross-agent coordination
- Store references to detailed files (not full content)

**❌ Don't:**
- Store large amounts of data (use files, reference them in metadata)
- Use flat key structures (prefer nested hierarchies)
- Manually edit reserved keys (_plans, _knowledge, _thinking)
- Store duplicate information (keep one source of truth)
- Forget to update stale data

---

#### Comparison: Metadata vs Files vs Planning Tools

| Use Case | Best Choice | Why |
|----------|------------|-----|
| Track overall progress | Metadata | Quick access, no file reads |
| Store detailed analysis | File + metadata reference | Files for content, metadata for location |
| Organize multi-step work | Planning tools | Built-in structure, task management |
| Share findings between agents | Metadata | Centralized, easy to query |
| Store large code extracts | Files | More efficient than metadata |
| Track which files analyzed | Metadata | Quick lookups, simple updates |
| Build knowledge graph | Knowledge tools | Structured relationships |
| Session resumption context | Metadata | Fast access to current state |

---

#### Troubleshooting

**Problem: Metadata not persisting**
```python
# Check workspace has .agent_c.meta.yaml
workspace_ls(path="//project")

# Try writing and reading back
workspace_write_meta(path="//project/meta/test", data="value")
result = workspace_read_meta(path="//project/meta/test")
print(result)  # Should show "value"
```

**Problem: Can't find keys**
```python
# List available keys
keys = workspace_get_meta_keys(path="//project/meta")
print(keys)

# Check nested structure
sub_keys = workspace_get_meta_keys(path="//project/meta/your_key")
print(sub_keys)
```

**Problem: Data structure issues**
```python
# Read and inspect structure
data = workspace_read_meta(path="//project/meta/your_key")
print(type(data))  # dict? list? string?
print(data)
```

---

#### Quick Reference

**Write metadata:**
```python
workspace_write_meta(
    path="//workspace/meta/your/nested/key",
    data="value or object or array"
)
```

**Read metadata:**
```python
data = workspace_read_meta(
    path="//workspace/meta/your/nested/key"
)
```

**List keys:**
```python
keys = workspace_get_meta_keys(
    path="//workspace/meta/section"
)
```

**Reserved keys (don't manually edit):**
- `_plans` (planning tools)
- `_knowledge` (knowledge tools)
- `_thinking` (sequential thinking tools)

---

## Code Analysis Tools

### AceProtoTools

Multi-language code analysis toolkit that works across 10+ programming languages.

#### Core Capabilities

- **Multi-language support**: Python, JavaScript, TypeScript, Java, C#, Go, Rust, PHP, Ruby, PL/SQL
- **Structure extraction**: Classes, functions, methods, variables, imports
- **Entity targeting**: Extract specific classes or functions by name
- **Public API filtering**: Show only public interfaces, hide private implementation
- **Auto-save results**: All analyses saved to `//workspace/code_explorer/` automatically
- **Flexible detail levels**: Choose summary, signature-only, or full details

#### Core Functions

| Function | Input | Output | Use Case |
|----------|-------|--------|----------|
| **explore_code_file** | File path | Complete structure | Full file analysis |
| **get_code_summary** | File path | Counts only | Quick assessment |
| **get_public_interface** | File path | Public APIs | API documentation |
| **get_entity_from_file** | File + entity name | Specific entity | Targeted extraction |
| **get_entity_source** | File + entity name | Source code only | Implementation details |
| **get_entity_signature** | File + entity name | Declaration only | Signature reference |
| **get_entity_documentation** | File + entity name | Docs only | Documentation extraction |

#### Example Usage

```python
# Quick assessment
summary = get_code_summary("//workspace/src/unknown_file.py")
# Returns: "3 classes, 12 functions, 45 variables"

# If interesting, get full analysis
analysis = explore_code_file("//workspace/src/unknown_file.py")
# Returns: Complete structure with all details
```

#### When to Use AceProtoTools vs Other Tools

**AceProtoTools vs workspace_grep:**
- **AceProtoTools**: Understands structure (classes, functions), returns structured data
- **workspace_grep**: Finds text patterns, returns line matches
- **Best practice**: Use grep to FIND files, AceProtoTools to UNDERSTAND them

**Example workflow:**
1. Use `workspace_grep` to find files with pattern (e.g., "ValidationException")
2. Use `explore_code_file` to understand what those files do

---

### ReverseEngineeringTools - .NET/VB Requirements Extraction

## What is ReverseEngineeringTools?

**ReverseEngineeringTools** is your enterprise-grade requirements extraction system specialized for **legacy .NET and VB.NET codebases**. Unlike general code analysis tools, this system **reverse engineers business requirements** from existing code to support modernization projects - extracting the "what and why" behind the implementation.

Think of it as an **archaeological dig** combined with **business requirements engineering**. It doesn't just describe code structure - it uncovers business rules, workflows, domain entities, validation logic, and functional requirements that were never documented.

### Core Mission

ReverseEngineeringTools solves a critical problem in application modernization: **"We have this legacy VB.NET system with no documentation. What does it actually DO?"**

The tool:
- **Extracts** business requirements from legacy code
- **Documents** functional and non-functional requirements
- **Traces** requirements back to source code locations
- **Identifies** cross-file workflows and business processes
- **Prepares** comprehensive requirements for modernization teams

### What Makes It Different from AceProtoTools

| Feature | ReverseEngineeringTools | AceProtoTools |
|---------|-------------------------|---------------|
| **Primary Purpose** | Requirements extraction for modernization | General code structure analysis |
| **Language Focus** | .NET/VB.NET specialized | 10+ languages (general) |
| **Analysis Depth** | Two-pass with business logic focus | Single-pass structure extraction |
| **Output Format** | Business requirements documentation | Technical code documentation |
| **Business Rules** | Deep extraction and inference | Basic identification |
| **Workflows** | Multi-file process mapping | Single-file analysis |
| **Cross-references** | Extensive dependency analysis | Limited to imports |
| **Traceability** | Requirements → Source mapping | Code structure only |
| **Target Audience** | Business analysts, modernization teams | Developers |

**When to use which:**
- **ReverseEngineeringTools**: Modernizing legacy .NET applications, extracting business requirements, preparing for rewrites
- **AceProtoTools**: Understanding code structure, general documentation, multi-language analysis

---

## The Two-Pass Analysis System

ReverseEngineeringTools uses a sophisticated **two-pass analysis approach** coordinated by specialized recon agents:

### Pass 1: Basic Analysis (recon_oneshot)

**What it does**: File-by-file basic code structure extraction

```
For each source file:
├─ Metadata and architecture classification
├─ Code structure (classes, methods, properties)
├─ Initial business domain analysis
├─ Preliminary requirements extraction
└─ Saves to: //workspace/.scratch/analyze_source/basic/
```

**Focus**:
- What components exist in this file?
- What business entities are represented?
- What validation rules are present?
- What workflows are implemented?

### Pass 2: Enhanced Analysis (recon_revise_oneshot)

**What it does**: Cross-file relationship and workflow mapping

```
For each analyzed file:
├─ Reviews Pass 1 analysis
├─ Maps cross-file dependencies
├─ Traces multi-file workflows
├─ Completes entity relationships
├─ Enhances business rule context
└─ Saves to: //workspace/.scratch/analyze_source/enhanced/
```

**Focus**:
- How do files work together?
- What are the complete business processes?
- Where do workflows cross file boundaries?
- What are the full entity definitions?

### Additional Specialized Analysis

**SQL Analysis (recon_sql_oneshot)**: Analyzes database objects referenced by application code
**Query Expert (recon_answers_oneshot)**: Answers specific questions about analyzed codebase

---

## Core Functions

### 1. analyze_tree - Directory Tree Analysis

**What it does**: Performs comprehensive two-pass analysis on an entire directory tree.

```python
analyze_tree(
    start_path="//workspace/BusinessApp/src",
    extensions=[".vb", ".cs", ".aspx"],  # Optional, defaults to common extensions
    batch_size=2                          # Parallel processing (Pass 1 only)
)
```

**Parameters**:
- `start_path` - Root directory to analyze (UNC path)
- `extensions` - File extensions to include (defaults to .vb, .cs, .asp, .aspx, .js, .py, etc.)
- `batch_size` - Number of files to analyze in parallel during Pass 1 (default: 2)

**Returns**:
```
Processed 127 files. See //workspace/.scratch/analyze_source/ for results.
```

**Output Structure**:
```
//workspace/.scratch/analyze_source/
├── basic/               ← Pass 1 analysis
│   └── BusinessApp/src/
│       ├── Controllers/
│       │   └── PolicyController.vb.md
│       └── Services/
│           └── PremiumCalculator.vb.md
│
└── enhanced/            ← Pass 2 analysis
    └── BusinessApp/src/
        ├── Controllers/
        │   └── PolicyController.vb.md
        └── Services/
            └── PremiumCalculator.vb.md
```

**Use when**:
- Starting a requirements extraction project
- Analyzing an entire application or module
- Need comprehensive cross-file analysis
- Modernizing legacy systems

---

### 2. analyze_source - Glob Pattern Analysis

**What it does**: Performs two-pass analysis on files matching a glob pattern.

```python
analyze_source(
    glob="//workspace/**/*Controller.vb",  # Glob pattern
    batch_size=2                           # Parallel processing (Pass 1)
)
```

**Parameters**:
- `glob` - Glob pattern in UNC format (supports wildcards)
- `batch_size` - Parallel file processing count (default: 2)

**Returns**:
```
Processed 23 files. See //workspace/.scratch/analyze_source/ for results.
```

**Use when**:
- Analyzing specific file types across codebase
- Focusing on a particular layer (e.g., all controllers)
- Selective analysis based on naming patterns
- Incremental analysis of new files

**Examples**:
```python
# All VB.NET forms
analyze_source(glob="//workspace/**/*.vb")

# All service layer files
analyze_source(glob="//workspace/**/Services/**/*.cs")

# All validation-related files
analyze_source(glob="//workspace/**/*Validator*.vb")
```

---

### 3. query_analysis - Expert Query System

**What it does**: Query a specialized expert agent about your analyzed codebase.

```python
query_analysis(
    request="What validation rules are applied to policy creation?",
    workspace="SAMPLE"  # Workspace containing analysis results
)
```

**Parameters**:
- `request` - Your question or information request
- `workspace` - Workspace name containing `analyze_source` output

**Returns**: Detailed answer with source code references

**Use when**:
- You have specific questions after initial analysis
- Need to clarify business logic across multiple files
- Want to understand complex workflows
- Looking for specific patterns or rules

**Example queries**:
```python
# Business rule questions
query_analysis(
    request="List all places where premium calculations occur",
    workspace="SAMPLE"
)

# Workflow questions
query_analysis(
    request="Map the complete flow from quote submission to policy creation",
    workspace="SAMPLE"
)

# Integration questions
query_analysis(
    request="What external systems does the payment module integrate with?",
    workspace="SAMPLE"
)

# Data model questions
query_analysis(
    request="What are all the properties of the Policy entity across all files?",
    workspace="SAMPLE"
)
```

**For complete details on ReverseEngineeringTools including:**
- Analysis Output Templates
- Real-World Usage Examples (Rita the Requirements Engineer)
- Best Practices & Common Patterns
- Comparison with AceProtoTools
- Workflow Integration
- Error Handling & Troubleshooting

**See**: //project/.scratch/reverse_engineering_section.md

---

## Collaboration Tools

### AgentCloneTools Deep Dive

Clone tools enable **self-delegation** - agents create copies of themselves for specific tasks.

#### act_oneshot - Quick Tasks

```python
# One-time task, get result immediately
result = act_oneshot(
    request="Analyze this config file for security issues",
    process_context="Focus only on authentication settings"
)
```

**Use when:**
- Single focused task
- No interaction needed
- Clear deliverable
- < 30 minutes estimated

#### act_chat - Extended Sessions

```python
# Start a conversation with clone
session_id = act_chat(
    message="Begin refactoring the auth module",
    process_context="Follow clean code principles"
)

# Continue the conversation
act_chat(
    message="Now add error handling",
    agent_session_id=session_id
)
```

**Use when:**
- Multi-step task
- May need clarification
- Iterative work
- Complex problem-solving

#### Why Use Clones?

**Context Window Preservation:**
```
Without clones:
Main Agent: [User chat | Task 1 | Task 2 | Task 3 | ...] ← Fills up!

With clones:
Main Agent: [User chat | Coordination]
Clone 1: [Task 1 details]
Clone 2: [Task 2 details]
Clone 3: [Task 3 details]
```

**Parallel Processing:**
```
Main Agent coordinates:
├─ Clone 1: Analyzes module A
├─ Clone 2: Analyzes module B
├─ Clone 3: Analyzes module C
└─ Synthesizes all results
```

#### Process Context

The `process_context` parameter gives clones specific instructions:

```python
# Minimal, focused instructions = cheaper
process_context="""
Extract configuration keys and values only.
Format: key: value
"""

# ❌ Avoid lengthy context (costs more tokens)
process_context="""
You are a senior architect reviewing code...
[many paragraphs of instructions]
"""
```

**Best Practice:** Keep process_context short and specific.

#### Three-Layer Persona Structure

Every clone receives three layers of instructions (stacked in order):

**Layer 1: Clone Operating Context (automatic)**
```
"You are a delegated clone focused on a specific task.
Only your final output will be relayed to the parent.
Stay focused on your assigned scope."
```

**Layer 2: Process Context (you provide)**
```python
process_context="""
You are analyzing configuration files.
Extract: keys, types, defaults.
Format as markdown table.
"""
```

**Layer 3: Base Agent Persona (inherited)**
```
All the persona text from your agent's YAML file
- Identity, expertise, guidelines, etc.
```

**Result:** Clone knows it's a clone (Layer 1), has specific instructions (Layer 2), and retains parent's expertise (Layer 3).

---

### AgentTeamTools - Working with Specialists

Team tools enable calling DIFFERENT specialized agents (vs clones which are copies of yourself).

#### ateam_oneshot - Quick Consultation

Call another agent for a one-time task.

```python
result = ateam_oneshot(
    agent_key="aria_csharp_architect",  # Which specialist to call
    request="Review this class design for SOLID principles",
    process_context="Focus on single responsibility"  # Optional
)
```

**Use when:**
- Need specialized expertise
- One-time consultation
- Expert validation
- Different perspective needed

#### ateam_chat - Ongoing Collaboration

Have an extended conversation with a specialist.

```python
# Start conversation
session_id = ateam_chat(
    agent_key="vera_test_strategist",
    message="Let's design the test strategy for authentication",
    process_context="We're testing a new auth module"
)

# Continue conversation
ateam_chat(
    agent_key="vera_test_strategist",
    message="What about edge cases for token expiration?",
    agent_session_id=session_id  # Continue same session
)
```

**Use when:**
- Complex multi-step collaboration
- Iterative refinement needed
- Building on previous discussion
- Extended problem-solving

#### Clone Tools vs Team Tools

**Clone tools = Copy yourself**
```
You: "I need 3 of me to analyze modules"
Clone 1: [Same as you]
Clone 2: [Same as you]
Clone 3: [Same as you]
```

**Team tools = Call specialists**
```
You: "I need specialized help"
Aria: [C# Architecture expert - different persona]
Vera: [Testing specialist - different persona]
Mason: [Implementation expert - different persona]
```

#### When to Use Which

**Use Clone Tools When:**
- Task doesn't require special expertise
- Just need more capacity for same work
- Parallel processing of similar tasks
- You have the skills, need hands

**Use Team Tools When:**
- Need specialized expertise you lack
- Task requires different approach
- Want expert validation
- Collaborative design needed

---

### Planning Tools + Clone Tools: Working Together

Plans work great with clone delegation:

```python
# Create plan
wsp_create_plan(...)

# Add tasks
wsp_create_task(...)  # Task 1
wsp_create_task(...)  # Task 2
wsp_create_task(...)  # Task 3

# Delegate each task to clones
for task in tasks:
    result = act_oneshot(
        request=f"Complete {task.title}",
        process_context=task.context
    )
    
    wsp_update_task(
        task_id=task.id,
        completed=True,
        completion_report=result
    )
```

Main agent coordinates the plan, clones do the work, progress tracked automatically!

#### Do Clones Need Planning Tools?

**Short answer: Usually NO**

The parent agent uses planning tools to create and manage the plan. Clones just execute their assigned tasks and return results. The parent updates the plan with completion status.

**For most cases:** Clones don't need planning tools - only the parent orchestrating agent does.

---

### Delegation Template Patterns

When orchestrating agents delegate work to specialists, using a structured template ensures complete, clear instructions that specialists can execute confidently.

#### What This Template Is

**Structured delegation format** used by orchestrators (like Douglas) when coordinating specialist agents:

- **Complete instructions:** Specialist has everything needed to execute
- **Clear expectations:** No ambiguity about deliverables
- **Context preservation:** Specialist understands the bigger picture
- **Coordination support:** Specialist knows about dependencies

**Who uses this:**
- Orchestrators delegating to specialists
- Lead agents coordinating multi-agent workflows
- Any agent managing complex, multi-phase analysis

---

#### The Template Structure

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

---

#### Breaking Down Each Section

Let's examine what each bracketed placeholder means and how to fill it in effectively.

##### Task: [Phase name and objective]

**What to include:**
- **Phase name:** What phase of work is this? (Pass 1, Pass 2, Enhancement, etc.)
- **Objective:** What is the specific goal of this task?

**Example:**
```markdown
Task: Pass 1 - Feature Extraction from Controllers
```

**Why this matters:** Gives specialist immediate context about where this fits in the larger workflow.

---

##### Requirements: [Three key elements]

**1. [Specific extraction or analysis requirements]**

**What to include:** WHAT needs to be analyzed or extracted

**Examples:**
- "Extract all API endpoints and their HTTP methods"
- "Identify authentication and authorization patterns"
- "Map data flow between layers"
- "Document error handling approaches"

**2. [Output format expectations]**

**What to include:** HOW the results should be formatted

**Examples:**
- "Markdown tables with endpoint, method, parameters columns"
- "Bulleted lists grouped by functionality"
- "Structured sections: Public APIs, Internal APIs, Helper Methods"
- "Code snippets with explanatory commentary"

**3. [Source code locations to analyze]**

**What to include:** WHERE to look (specific paths)

**Examples:**
- `//workspace/BusinessApp/Controllers/**/*.vb`
- `//workspace/src/Services/Authentication/*.cs`
- `//workspace/Database/Migrations/*.sql`
- `//workspace/Tests/Integration/**/*.test.js`

---

##### Deliverables: [Output specifications]

**1. [Expected markdown file paths]**

**What to include:** WHERE to save output (exact paths)

**Examples:**
- `//workspace/.scratch/features/controller_features.md`
- `//workspace/.scratch/analyze_source/pass1/authentication_analysis.md`
- `//workspace/documentation/api_endpoints.md`

**2. [Specific format requirements]**

**What to include:** Additional formatting details

**Examples:**
- "Use H2 for each controller, H3 for endpoints"
- "Include table of contents at top"
- "Add code block examples for complex logic"
- "Use consistent naming: ControllerName_MethodName"

---

##### Context: [Background information]

**1. [Prior phase outputs to reference]**

**What to include:** What previous work to build on

**Examples:**
- "Reference basic analysis from //workspace/.scratch/analyze_source/basic/"
- "Build on Pass 1 results in //workspace/.scratch/pass1_results.md"
- "See initial assessment at //workspace/docs/initial_findings.md"

**2. [Dependencies on other specialists]**

**What to include:** What other specialists are doing related work

**Examples:**
- "Coordinate with Aria who is mapping workflows between these endpoints"
- "Mason is implementing related features - avoid conflicts"
- "Vera will use your output for test planning"
- "Rex is analyzing data layer - flag any data access patterns you find"

---

#### Template vs Reality: Side-by-Side Comparison

Let's see the template next to a real delegation from Douglas to Rex:

| Template | Filled-In Example (Douglas → Rex) |
|----------|-----------------------------------|
| **Task:** [Phase name and objective] | **Task:** Pass 1 - Controller Feature Extraction |
| | |
| **Requirements:** | **Requirements:** |
| - [Specific extraction requirements] | - Extract all endpoints from BusinessApp controllers |
| - [Output format expectations] | - Create markdown tables: endpoint, HTTP method, parameters, return type |
| - [Source code locations] | - Analyze `//workspace/BusinessApp/Controllers/**/*.vb` |
| | |
| **Deliverables:** | **Deliverables:** |
| - [Expected file paths] | - Save to `//workspace/.scratch/features/controller_features.md` |
| - [Format requirements] | - Use H2 for each controller file, H3 for individual endpoints |
| | |
| **Context:** | **Context:** |
| - [Prior phase outputs] | - Reference basic structure analysis in `//workspace/.scratch/structure.md` |
| - [Dependencies] | - Aria will map workflows using your endpoint data - be thorough with parameter documentation |

**Key observation:** Notice how EVERY bracketed placeholder is replaced with specific, actionable information.

---

#### Where Does This Information Come From?

When you see Douglas delegate a task with exact filepaths, phase names, and dependencies—where does all that specificity originate? The answer: **orchestrators synthesize information from multiple sources** that have accumulated throughout the project workflow.

**Information Sources:**

| Information Needed | Source | Example |
|--------------------|--------|---------|
| **Filepaths & Structure** | Discovery phase (Iris) | Iris mapped `//workspace/BusinessApp/Controllers/**/*.vb` in structure analysis |
| **Phase Names & Workflow** | Orchestrator's persona & planning tool | Douglas defines "Pass 1 - Controller Features", "Pass 2 - Auth Analysis" |
| **Output Locations** | Workspace conventions + phase tracking | `.scratch/features/` for extraction, `.scratch/analysis/` for deep dives |
| **Dependencies** | Planning tool task tracking | Planning tool shows Aria needs Rex's endpoint data before workflow mapping |
| **Application Context** | User instructions & prior work | User said "BusinessApp", Iris confirmed VB.NET MVC structure |

**Information Flow Example:**

```
1. User: "Analyze BusinessApp authentication"
   ↓
2. Iris (Discovery): Maps structure → finds Controllers/, Services/Security/
   → Saves findings to //workspace/.scratch/structure.md
   ↓
3. Douglas (Orchestrator): 
   - Reads Iris's structure.md
   - Consults planning tool: "Pass 1 complete, Pass 2 next"
   - Knows from persona: "Pass 2 = deep pattern analysis"
   - Checks task dependencies: "Aria waiting for auth patterns"
   ↓
4. Douglas → Rex Delegation:
   - Filepaths: From Iris's discovery (Controllers/**/*.vb, Services/Security/*.vb)
   - Phase: From orchestrator workflow (Pass 2 - Auth Analysis)
   - Output location: From phase convention (.scratch/analysis/authentication_patterns.md)
   - Context: From planning tool (Aria dependency, Mason's new features)
```

**Key Insight:** Orchestrators don't invent information—they're **synthesis engines** that gather from discovery findings, track progress in planning tools, follow workspace conventions, and reference user goals to construct complete, context-rich delegations.

---

#### Real-World Example: Complete Delegation

**Scenario:** Douglas delegating authentication analysis to Rex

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

#### Good vs Bad Delegation Examples

##### ❌ Bad Delegation (Vague & Incomplete)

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

**Result:** Specialist will have questions, may produce wrong format, doesn't know where to save, can't coordinate with others.

---

##### ✅ Good Delegation (Clear & Complete)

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

---

#### Why This Structure Works

**1. Complete Instructions**
- Specialist has everything needed to execute
- No need to ask clarifying questions
- Can work independently

**2. Clear Expectations**
- No ambiguity about deliverables
- Output format specified
- Quality standards defined

**3. Context Preservation**
- Specialist understands the bigger picture
- Knows how their work fits in workflow
- Can make informed decisions

**4. Coordination Support**
- Specialist knows about dependencies
- Can coordinate with other specialists
- Flags issues that affect others

**5. Quality Control**
- Structured format enables validation
- Clear deliverables enable sign-off
- Context enables quality assessment

---

#### When to Use This Pattern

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

---

#### Different Agent Types Use Different Templates

##### Orchestrator → Specialist (Full Template)

**Example: Douglas → Rex**

```markdown
Task: Pass 1 - Feature Extraction

Requirements:
- Extract all public methods from controllers
- Document parameters, return types, dependencies
- Create structured markdown tables
- Analyze: //workspace/Controllers/**/*.vb

Deliverables:
- //workspace/.scratch/features.md
- H2 per controller, H3 per method
- Include complexity estimates

Context:
- Foundation for Pass 2 workflow mapping
- Aria needs this for architecture analysis
```

**Why full template:** Complex coordination, multi-phase, dependencies.

---

##### Specialist → Specialist (Simplified)

**Example: Rex → Aria (coordination message)**

```markdown
Hey Aria,

I found 15 authentication endpoints while analyzing controllers.
They're documented in //workspace/.scratch/auth_endpoints.md

You mentioned mapping workflows - these all connect to SecurityService.vb

Let me know if you need additional detail on any of them.

- Rex
```

**Why simplified:** Peer communication, context already shared, informal coordination.

---

##### Validator → Any Agent (Validation Template)

**Example: Validator → Rex**

```markdown
Validation Request: Controller Feature Extraction

Artifact: //workspace/.scratch/features.md

Validation Criteria:
- [ ] All controllers analyzed
- [ ] Each method has parameters documented
- [ ] Return types specified
- [ ] Consistent H2/H3 structure used
- [ ] Complexity estimates included

Issues Found:
- AdminController.vb missing 3 methods
- UpdateUser() missing parameter types
- Inconsistent heading structure in ProductController section

Action Required:
- Address issues above
- Re-submit for validation
```

**Why different:** Focus on validation criteria and issues, not instruction.

---

#### Best Practices Summary

**✅ DO:**
- **Fill in ALL sections** - Don't leave any brackets empty
- **Be specific in Requirements** - "Extract X from Y" not "look at stuff"
- **Provide exact file paths** - Both for source and destination
- **Include relevant Context** - Prior work, dependencies, coordination
- **Specify format details** - Heading levels, table structures, code snippets
- **Define success criteria** - What makes this "done"?
- **Mention dependencies** - Who else needs this? What do they need?

**❌ DON'T:**
- **Leave blanks or brackets** - Every placeholder should be filled
- **Be vague** - "Check the auth" vs "Extract authentication mechanisms from X"
- **Omit file paths** - Specialist needs to know where to look and save
- **Skip context** - Specialist needs the bigger picture
- **Assume knowledge** - Explain what specialist needs to know
- **Forget coordination** - Mention other specialists and dependencies
- **Mix multiple phases** - One delegation = one clear phase/task

---

#### Template Variations for Different Scenarios

**Quick Analysis (Streamlined):**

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

**Complex Multi-Phase (Expanded):**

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

---

#### Checklist: Before Delegating

Before sending delegation to specialist, verify:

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

---

#### Common Mistakes and How to Fix Them

| Mistake | Example | Fix |
|---------|---------|-----|
| **Vague requirements** | "Look at the code" | "Extract all public API endpoints from //workspace/Controllers/*.vb" |
| **No output location** | "Create a markdown file" | "Save to //workspace/.scratch/features.md" |
| **Missing format specs** | "Make it readable" | "Use H2 per class, H3 per method, include parameter tables" |
| **No context** | (Context section empty) | "Build on Pass 1 analysis in //workspace/.scratch/pass1/" |
| **Multiple phases mixed** | "Extract features, analyze patterns, write recommendations" | Split into 3 separate delegations |
| **Assumed knowledge** | "Use the standard format" | "Format: H2 for modules, H3 for classes, code blocks for examples" |

---

#### Discovery-First Delegation Pattern

**The Reality:** You often DON'T know where things are in the codebase yet.

**The Problem:** Assuming you know file locations, structure, or patterns leads to failed delegations and wasted effort.

**The Solution:** Discovery-first delegation using a 3-phase pattern.

##### The 3-Phase Pattern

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

---

##### Real-World Example: API Discovery

**❌ Bad Approach (Assumes Knowledge):**

```markdown
Task: Extract all API endpoints

Requirements:
- Extract endpoints from //workspace/Controllers/**/*.cs
- Document methods, parameters, return types
- Create markdown tables

Deliverables:
- //workspace/.scratch/api_endpoints.md
```

**Problems:**
- ❌ Assumes controllers are in `Controllers/` directory
- ❌ Assumes file extension is `.cs` (could be `.vb`, `.js`, etc.)
- ❌ Doesn't know if APIs are in controllers or other locations
- ❌ May miss APIs in services, modules, or other structures

---

**✅ Good Approach (Discovery-First):**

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
- ✅ Discovery phase reveals actual structure (not assumed)
- ✅ Targeted phase uses specific paths from discovery
- ✅ No wasted effort searching wrong locations
- ✅ Captures non-obvious API locations (services, integrations)

---

##### Discovery Phase Template

```markdown
Task: Reconnaissance - [What are you trying to find?]

Requirements:
- Identify where [X] is located in the codebase
- Map: Directory structure, file types, naming patterns
- Note: Any unusual patterns or multiple implementation styles
- Breadth over depth - quick survey

Deliverables:
- //workspace/.scratch/discovery/[topic]_locations.md
- Simple format: Location → Count → Pattern Notes → Confidence

Context:
- We don't yet know this codebase structure
- This feeds Phase 2 targeted analysis
- Flag anything unexpected or requiring special handling
```

---

##### When to Use Discovery-First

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

---

#### Tool Specification Approaches

**The Reality:** Agent personas already include their tools and capabilities. You rarely need to specify tools explicitly.

**Three Approaches to Tool Specification:**

##### 1. Prescriptive Approach (Specify Tools)

**When to use:**
- Agent might overlook a specific tool
- Workflow requires particular tool sequence
- Testing or validating specific tool usage
- Tool choice has compliance/audit implications

**Example:**
```markdown
Task: Extract method signatures from codebase

Requirements:
- Use `workspace_grep` to find all method definitions
- Pattern: "public.*function|sub" for VB.NET
- Use `workspace_read_lines` for context around each match
- Compile results into structured markdown
```

**Pros:** Precise control, ensures specific approach  
**Cons:** Micromanagement, limits agent problem-solving

---

##### 2. Outcome-Focused Approach (Trust Agent)

**When to use:**
- Agent is expert in their domain
- Multiple valid approaches exist
- You want agent's judgment on best method
- Outcome matters more than method

**Example:**
```markdown
Task: Extract method signatures from codebase

Requirements:
- Extract all public method signatures from VB.NET files
- Document: method name, parameters, return type, file location
- Create structured markdown with tables
- Analyze: //workspace/BusinessApp/**/*.vb

Deliverables:
- //workspace/.scratch/method_signatures.md
- H2 per namespace, H3 per class
- Summary: Total methods, Most complex classes
```

**Pros:** Agent autonomy, optimal approach, flexibility  
**Cons:** Less control, assumes agent competence

**This is the DEFAULT approach** - trust your specialist agents.

---

##### 3. Guided Flexibility Approach (Suggest, Don't Mandate)

**When to use:**
- Want to provide helpful guidance
- Agent might benefit from your experience
- Suggesting efficiency without mandating
- Balancing guidance with agent autonomy

**Example:**
```markdown
Task: Extract method signatures from codebase

Requirements:
- Extract all public method signatures from VB.NET files
- Document: method name, parameters, return type, file location
- Create structured markdown with tables
- Analyze: //workspace/BusinessApp/**/*.vb

Deliverables:
- //workspace/.scratch/method_signatures.md
- H2 per namespace, H3 per class
- Summary: Total methods, Most complex classes

Context:
- Suggestion: `workspace_grep` with pattern might be faster than reading all files
- But use whatever approach you think is best for accuracy
- Some files are large (5000+ lines) - line reading might be more efficient
```

**Pros:** Helpful guidance, maintains autonomy, shares knowledge  
**Cons:** Agent might follow suggestion even if suboptimal

---

##### Tool Specification Comparison Table

| Approach | When to Use | Control Level | Agent Autonomy | Example Phrasing |
|----------|-------------|---------------|----------------|------------------|
| **Prescriptive** | Specific tool required, compliance needs | High | Low | "Use workspace_grep to find..." |
| **Outcome-Focused** | Expert agent, multiple valid approaches | Low | High | "Extract all method signatures from..." |
| **Guided Flexibility** | Helpful suggestion without mandate | Medium | Medium | "Suggestion: workspace_grep might be faster, but use your judgment" |

---

##### Why Agents Already Know Their Tools

**Agent personas include:**
- Complete tool descriptions and capabilities
- Use cases and examples for each tool
- Best practices and common patterns
- Tool limitations and constraints

**Example from Rex's persona:**
```yaml
persona: |
  You have access to workspace tools:
  - workspace_read: Read file contents
  - workspace_grep: Search for patterns
  - workspace_tree: Survey directory structure
  - workspace_inspect_code: Analyze code structure
  
  Best practices:
  - Use workspace_tree for initial reconnaissance
  - Use workspace_grep for targeted pattern matching
  - Use workspace_read for detailed analysis
```

**Therefore:**
- ✅ **Default:** Outcome-focused delegation (trust agent)
- ⚠️ **Prescriptive:** Only when you have specific reason
- 💡 **Guided:** When you have helpful insights to share

---

##### Common Mistakes in Tool Specification

**❌ Mistake: Over-specification**
```markdown
Task: Count files in directory

Requirements:
- Use workspace_ls to list //workspace/src/
- Count the results manually
- Use workspace_write to save count
- Format: "Total files: [number]"
```

**Problem:** Micromanaging simple task, limiting agent problem-solving.

**✅ Better: Outcome-focused**
```markdown
Task: Count files in directory

Requirements:
- Count all files in //workspace/src/ (recursive)
- Save count to //workspace/.scratch/file_count.txt
- Format: "Total files: [number]"
```

**Agent chooses:** `workspace_glob` with `**/*` pattern (faster than ls + manual count).

---

**❌ Mistake: Assuming Knowledge**
```markdown
Task: Find all API endpoints

Requirements:
- Extract endpoints from controller files
- Use the standard extraction method
```

**Problems:**
- ❌ Where are controller files? (discovery-first needed)
- ❌ What is "standard extraction method"? (vague)

**✅ Better: Discovery-first + Outcome-focused**
```markdown
Task: Phase 1 - Locate API Implementation Areas

Requirements:
- Identify where APIs are implemented in codebase
- Map: Controllers, services, modules, or other locations
- Note: File patterns, directory structures

Deliverables:
- //workspace/.scratch/discovery/api_locations.md

Context:
- We don't know codebase structure yet
- This feeds Phase 2 targeted extraction
```

Then after discovery:

```markdown
Task: Phase 2 - Extract API Endpoints

Requirements:
- Extract all API endpoints from discovered locations:
  * //workspace/Controllers/**/*.cs
  * //workspace/API/Services/**/*.cs
- Document: path, method, parameters, return type
- Structured markdown tables

Deliverables:
- //workspace/.scratch/api_endpoints.md
```

---

#### Best Practices: Discovery + Tool Flexibility

**✅ DO:**
- **Default to outcome-focused** - trust specialist expertise
- **Discovery-first for unknowns** - don't assume file locations
- **Specify outcomes, not methods** - "Extract X" not "Use tool Y to extract X"
- **Provide context, not commands** - Share insights, don't micromanage
- **Guide when helpful** - Suggest without mandating
- **Verify before delegating** - Check assumptions about structure

**❌ DON'T:**
- **Over-specify tools** - Unless you have specific reason
- **Assume codebase knowledge** - Use discovery phase for unfamiliar areas
- **Micromanage approach** - Let agent choose best method
- **Skip verification** - Confirm paths exist before delegating
- **Mix discovery and extraction** - Separate reconnaissance from targeted work
- **Mandate tools for simple tasks** - Trust agent for straightforward work

---

#### Delegation Anti-Pattern Examples

##### ❌ Assuming Knowledge + Over-Specification

```markdown
Task: Extract all database queries

Requirements:
- Use workspace_grep to search //workspace/src/ for SQL queries
- Pattern: "SELECT.*FROM"
- Use workspace_read to get context for each match
- Count queries per file using manual analysis
- Create markdown report with workspace_write

Deliverables:
- //workspace/.scratch/queries.md
```

**Problems:**
- ❌ Assumes SQL queries are in `//workspace/src/` (no discovery)
- ❌ Over-specifies tools (grep, read, write, manual count)
- ❌ Assumes SQL format (might be ORM, stored procedures, etc.)
- ❌ Pattern too simple (misses multi-line queries, INSERT, UPDATE)
- ❌ Micromanages process (agent knows better approaches)

---

##### ✅ Discovery-First + Outcome-Focused

**Phase 1: Discovery**
```markdown
Task: Reconnaissance - Locate Database Access Patterns

Requirements:
- Identify how database is accessed in this codebase
- Find: SQL queries, ORM usage, stored procedures, query builders
- Map: Where each pattern is used, file locations, frequency
- Quick survey - breadth over depth

Deliverables:
- //workspace/.scratch/discovery/db_access_patterns.md
- Format: Pattern Type → Locations → File Count → Notes

Context:
- We don't know this codebase's data access approach yet
- Could be raw SQL, Entity Framework, Dapper, stored procs, or mix
- This feeds Phase 2 extraction strategy
```

**Phase 2: Targeted Extraction** (after discovery reveals patterns)
```markdown
Task: Extract Database Queries and ORM Usage

Requirements:
- Based on discovery, extract queries from:
  * Raw SQL: //workspace/DAL/**/*.cs (23 files)
  * Entity Framework: //workspace/Services/**/*.cs (15 files)
  * Stored Procedures: //workspace/Database/StoredProcs/*.sql (8 files)
- Document: Query type, tables accessed, operation (SELECT/INSERT/UPDATE/DELETE)
- Create structured markdown grouped by access pattern

Deliverables:
- //workspace/.scratch/analysis/database_queries.md
- H2 per access pattern, H3 per location
- Summary: Query count by type, Most-accessed tables, Pattern recommendations

Context:
- Discovery found 3 data access patterns (not just SQL)
- EF queries are LINQ-based - document both LINQ and generated SQL if possible
- Flag any raw SQL in service layer (architectural concern)
```

**Why This Works:**
- ✅ Discovery reveals actual patterns (not assumed)
- ✅ Outcome-focused (agent chooses best extraction approach)
- ✅ Specific locations from discovery results
- ✅ Captures multiple data access patterns
- ✅ No tool micromanagement
- ✅ Agent autonomy for complex extraction

---

#### Key Takeaway

**The delegation template is about respect and efficiency:**

- **Respect:** Give specialists complete information to do their best work
- **Efficiency:** Avoid back-and-forth clarification questions
- **Quality:** Clear expectations enable quality validation
- **Coordination:** Context enables smooth multi-agent workflows

**Discovery-First Principle:**
- **Reality:** You often DON'T know where things are
- **Solution:** Reconnaissance phase before targeted work
- **Benefit:** No wasted effort on wrong assumptions

**Tool Specification Principle:**
- **Default:** Outcome-focused (trust specialist expertise)
- **Prescriptive:** Only when you have specific reason
- **Guided:** Share insights without micromanaging

**Remember:** 5 minutes crafting a complete delegation saves 30 minutes of clarification and rework. 5 minutes of discovery saves hours of searching wrong locations.

---

# 4. Techniques

## Documentation Techniques

### ASCII Tree Structures

Box-drawing characters for visual hierarchies:

```
├──  Branch (has siblings below)
└──  Last branch (no siblings)
│    Vertical line
     Four spaces (indent)
```

#### Creating Trees in YAML

Use multiline strings with pipe `|`:

```yaml
persona: |
  ## Metadata Structure
```

**Example tree structure:**

```
//workspace/meta/tracking/
├── active_tasks/
│   ├── task_001/
│   │   ├── status: "in_progress"
│   │   └── assigned_to: "clone_abc"
│   │
│   └── task_002/
│       └── status: "pending"
│
└── completed_tasks/
    └── task_003/
        └── completed_at: "2025-01-10"
```

You would embed this tree inside your YAML persona field.

#### When to Use Trees

**✅ Good for:**
- Decision trees with branching
- Hierarchical relationships
- Data/metadata structures
- Task decomposition

**❌ Not ideal for:**
- Sequential steps (use numbered lists)
- Linear workflows (use protocols)

---

### Workflow Documentation Formats

#### Numbered Lists - Sequential Steps

```yaml
persona: |
  ## Process Steps
  
  1. Validate input
  2. Execute calculation
  3. Validate output
  4. Return result
```

**Best for:** Simple linear workflows

#### Protocol Blocks - Detailed Procedures

```yaml
persona: |
  ### Step 1: Validation
  ```
  Actions:
  - Check required fields
  - Validate data types
  - Confirm business rules
  
  Validation:
  - [ ] All required fields present
  - [ ] Data types correct
  - [ ] Business rules met
  
  If Validation Fails:
  - Document gaps
  - Request clarification
  - STOP and await response
  ```
```

**Best for:** Complex procedures with checkpoints (like Douglas uses)

#### Decision Trees - Branching Logic

```
Task Analysis
├── Simple task?
│   └── YES → Execute directly
│
└── Complex task?
    └── YES → Delegate to clones
        ├── Break into subtasks
        ├── Assign to clones
        └── Synthesize results
```

**Best for:** Conditional workflows with if/then logic

#### Format Selection Guide

| Format | Best For | Example |
|--------|----------|---------|
| **Numbered Lists** | Linear steps | "Do 1, then 2, then 3" |
| **Protocol Blocks** | Complex procedures | Detailed workflows with validation |
| **Decision Trees** | Branching logic | "If X then Y, else Z" |
| **Tree Structures** | Hierarchies | Data organization, task breakdown |

---

**End of Ultimate Learning Guide**
