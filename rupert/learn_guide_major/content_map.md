# Content Map: Ultimate Learning Guide Transformation

**Generated**: 2024-12-19  
**Source**: `//rupert/learn_guide_major/ultimate_learning_guide.md` (5,645 lines)  
**Purpose**: Complete mapping for transformation from monolithic to modular structure

---

## Summary Statistics

- **Total sections identified**: 89
- **FUND items**: 11
- **SETP items**: 18
- **TOOL items**: 10 suites (60+ functions)
- **TECH items**: 3
- **Reclassifications needed**: 1 (Two-Pass Analysis System)

---

## Category: Concepts & Fundamentals (FUND-XXX)

### FUND-001: Understanding Code Structure - Units, Classes, and Modules
- **Lines**: 6-61
- **Content**: Hierarchical explanation of code organization from units → classes → modules → application. Includes definitions, code examples, and the relationship hierarchy.
- **Cross-refs**: None (foundational concept)
- **Notes**: Clean, well-structured. Good starting point for fundamentals.

### FUND-002: What Is a Unit?
- **Lines**: 65-100
- **Content**: Detailed definition of a unit as smallest testable piece of code. Includes real C# example from PremiumCalculator showing unit characteristics.
- **Cross-refs**: FUND-001 (units within class hierarchy), FUND-003 (what tests these units)
- **Notes**: Contains practical example. No restructuring needed.

### FUND-003: What Are Unit Tests?
- **Lines**: 102-148
- **Content**: Definition of unit tests, the Arrange-Act-Assert pattern, real test examples, multiple tests for one unit concept.
- **Cross-refs**: FUND-002 (tests validate units), FUND-004 (why they matter)
- **Notes**: Good examples from actual test code.

### FUND-004: Why Unit Tests Matter
- **Lines**: 152-182
- **Content**: Four key reasons - catching bugs, documenting behavior, enabling safe changes, building confidence. Includes before/after examples.
- **Cross-refs**: FUND-003 (what unit tests are)
- **Notes**: Practical benefits clearly explained.

### FUND-005: Test Types Comparison
- **Lines**: 185-196
- **Content**: Comparison table of unit vs integration vs system tests. Speed, dependencies, scope.
- **Cross-refs**: FUND-003 (unit test definition)
- **Notes**: Quick reference table. Standalone section.

### FUND-006: Real Example from SAMPLE Codebase
- **Lines**: 199-234
- **Content**: Complete working test example from VrTests/EmailValidatorTests.cs showing three test scenarios.
- **Cross-refs**: FUND-003 (unit test pattern), FUND-002 (EmailValidator is the unit)
- **Notes**: Concrete, real-world example.

### FUND-007: Quick Mental Model (Car Analogy)
- **Lines**: 237-253
- **Content**: Car analogy explaining units (brake pedal), unit tests (testing brake), integration tests (brake + wheels + engine), system tests (test drive).
- **Cross-refs**: FUND-002 (unit), FUND-003 (unit test), FUND-005 (test types)
- **Notes**: Helpful teaching metaphor. Consider keeping as standalone.

### FUND-008: Understanding budget_tokens vs max_tokens
- **Lines**: 1901-2089
- **Content**: Detailed explanation of thinking budget (budget_tokens) vs response length (max_tokens), their relationship, cost implications, when to adjust, common configurations.
- **Cross-refs**: SETP-001 (agent configuration), SETP-002 (agent YAML structure)
- **Notes**: Currently in Section 2 but conceptual. Could stay in SETP or move to FUND.

### FUND-009: Variable Substitution (prompt_metadata)
- **Lines**: 425-738
- **Content**: How variable substitution works with prompt_metadata, examples of $variable_name pattern, who decides keys, comparison with workspace metadata.
- **Cross-refs**: SETP-001 (agent YAML), SETP-003 (workspace metadata)
- **Notes**: Core concept referenced throughout agent setup.

### FUND-010: YAML Structure Basics
- **Lines**: 386-421
- **Content**: Nested dictionaries, lists/arrays, hierarchy, indentation rules (2 spaces, no tabs).
- **Cross-refs**: SETP-001 (used in agent configuration)
- **Notes**: Foundation for understanding agent YAML files.

### FUND-011: Workspace Metadata Concept
- **Lines**: 3397-3448
- **Content**: What workspace metadata is, file location (.agent_c.meta.yaml), structure explanation, comparison with prompt_metadata.
- **Cross-refs**: FUND-009 (prompt_metadata vs workspace metadata), TOOL-001 (WorkspaceTools manage it)
- **Notes**: Conceptual foundation before tool usage.

---

## Category: Agent Setup (SETP-XXX)

### SETP-001: Agent Configuration - YAML Categories
- **Lines**: 258-310
- **Content**: Agent category system, special system categories (domo, assist, realtime), team formation through categories, key rules.
- **Cross-refs**: None
- **Notes**: Clean introduction to agent config system.

### SETP-002: YAML File Anatomy
- **Lines**: 314-383
- **Content**: Complete YAML file structure breakdown - version, key, name, model_id, tools, agent_params, prompt_metadata, category, persona. Key field details.
- **Cross-refs**: SETP-001 (category system), FUND-010 (YAML basics), FUND-009 (prompt_metadata)
- **Notes**: Central reference for agent YAML structure.

### SETP-003: Persona Structure Blueprint - 7-Position Model
- **Lines**: 742-1098
- **Content**: Complete persona structure guide with 7 positions - Identity, Rules, Environment, Expertise, Collaboration, Quality, Personality. Includes examples for each position.
- **Cross-refs**: SETP-002 (persona is part of YAML), multiple examples from various sections
- **Notes**: Major structural guide. Has extensive subsections for each position.

### SETP-004: Agent Type Patterns
- **Lines**: 1268-1427
- **Content**: Three agent patterns - DOMO Orchestrator, Specialist (Team Member), Validator/Gatekeeper. Complete pattern descriptions with examples.
- **Cross-refs**: SETP-003 (persona structure)
- **Notes**: Reference patterns for creating different agent types.

### SETP-005: Decision Trees for Agent Design
- **Lines**: 1429-1530
- **Content**: Four decision trees - "What Agent Type Pattern?", "Where Does This Content Belong?", "What Heading Level?", "Should I Create a Subsection?"
- **Cross-refs**: SETP-003 (persona structure), SETP-004 (agent patterns)
- **Notes**: Practical decision-making tools.

### SETP-006: Common Anti-Patterns
- **Lines**: 1531-1841
- **Content**: Ten anti-patterns to avoid - Flat Structure, Missing Positions, Vague Identity, Generic Rules, Tool Dumps, Personality-Only, Inconsistent Heading Levels, No Concrete Examples, Unclear Collaboration, Mixing Concerns.
- **Cross-refs**: SETP-003 (what to do correctly), SETP-004 (agent patterns)
- **Notes**: Important warnings section. Each anti-pattern with example.

### SETP-007: Quick Reference - Building a Persona
- **Lines**: 1843-1898
- **Content**: Summary checklist for persona creation covering all 7 positions.
- **Cross-refs**: SETP-003 (full persona blueprint)
- **Notes**: Quick reference summary.

### SETP-008: Critical Interaction Guidelines
- **Lines**: 816-824
- **Content**: Non-negotiable rules - STOP if paths don't exist, verify before operations, no placeholder paths.
- **Cross-refs**: Multiple agent personas reference these
- **Notes**: High-priority operating rules.

### SETP-009: Reflection Rules
- **Lines**: 825-858
- **Content**: When agents MUST use think tool - reviewing code, reading plans, planning complex work, analyzing bugs, etc.
- **Cross-refs**: Multiple agent personas
- **Notes**: Standard reflection protocol.

### SETP-010: Workspace Organization Guidelines
- **Lines**: 859-909
- **Content**: Workspace usage patterns, scratchpad management, file operations standards, trash management, workspace conventions.
- **Cross-refs**: TOOL-001 (WorkspaceTools), FUND-011 (workspace metadata)
- **Notes**: Standard workspace practices.

### SETP-011: Clone Delegation Framework
- **Lines**: 1002-1011
- **Content**: When to delegate to clones, clone task design principles, context management.
- **Cross-refs**: TOOL-007 (AgentCloneTools), TECH-002 (delegation patterns)
- **Notes**: May overlap with TECH-002 - review during transformation.

### SETP-012: Orchestration Workflow
- **Lines**: 910-936
- **Content**: Phase-based orchestration pattern - Project Setup (execute directly), Feature Extraction (delegate to specialists).
- **Cross-refs**: SETP-004 (DOMO Orchestrator pattern), TOOL-006 (Planning Tools)
- **Notes**: Specific to orchestrator agents.

### SETP-013: Use Case Extraction Process
- **Lines**: 937-980, 1177-1198
- **Content**: What is a use case, use case extraction process - code flow tracing, use case identification, use case naming.
- **Cross-refs**: TOOL-008 (ReverseEngineeringTools)
- **Notes**: Domain-specific process for reverse engineering.

### SETP-014: Team Collaboration Excellence
- **Lines**: 981-1001, 1151-1176
- **Content**: Team communication protocols, delegating to specialists, escalation handling.
- **Cross-refs**: TOOL-007 (AgentCloneTools), TOOL-009 (AgentTeamTools)
- **Notes**: Multi-agent collaboration standards.

### SETP-015: Quality Gates and Validation Framework
- **Lines**: 1055-1095
- **Content**: Three-level validation system, self-validation checklist with decision trees.
- **Cross-refs**: TOOL-006 (Planning Tools for quality gates)
- **Notes**: Quality assurance framework.

### SETP-016: Professional Personality Guidelines
- **Lines**: 1096-1149
- **Content**: Professional communication standards, personality principles, tone guidelines.
- **Cross-refs**: SETP-003 Position 7 (personality section)
- **Notes**: Communication style guidelines.

### SETP-017: Heading Hierarchy Rules
- **Lines**: 1120-1267
- **Content**: When to use each heading level (##, ###, ####), visual hierarchy examples, common mistakes, decision tree for heading levels.
- **Cross-refs**: SETP-003 (persona structure uses headings)
- **Notes**: Markdown formatting standards for personas.

### SETP-018: Planning Coordination Guidelines
- **Lines**: Distributed throughout Section 2
- **Content**: When to create plans, plan structure and organization, task breakdown principles, context field usage, progress tracking, quality gates, delegation control, lessons learned capture.
- **Cross-refs**: TOOL-006 (WorkspacePlanningTools)
- **Notes**: May be redundant with tool documentation - review during transformation.

---

## Category: Tools (TOOL-XXX)

### TOOL-001: WorkspaceTools (Suite)
- **Lines**: 2095-2107 (overview), 2108-2170 (workspace_tree detail)
- **Content**: Core workspace manipulation - read, write, ls, tree, grep, mv, cp capabilities.
- **Structure**: Suite with multiple functions (needs subdirectory)
- **Functions**:
  - **TOOL-001-A: workspace_tree** (Lines 2108-2170) - Visual directory structure generation
  - **TOOL-001-B: workspace_read** (Referenced but not detailed in doc)
  - **TOOL-001-C: workspace_write** (Referenced but not detailed in doc)
  - **TOOL-001-D: workspace_ls** (Referenced but not detailed in doc)
  - **TOOL-001-E: workspace_grep** (Referenced but not detailed in doc)
  - **TOOL-001-F: workspace_mv** (Referenced but not detailed in doc)
  - **TOOL-001-G: workspace_cp** (Referenced but not detailed in doc)
- **Cross-refs**: SETP-010 (workspace organization), FUND-011 (workspace metadata concept)
- **Notes**: Only workspace_tree has detailed documentation. Other functions referenced but need extraction from tool system docs or brief descriptions.

### TOOL-002: WorkspacePlanningTools (Suite)
- **Lines**: 2172-2314
- **Content**: Structured planning system - create plans, add tasks, track progress, update status.
- **Structure**: Suite with multiple functions (needs subdirectory)
- **Functions**:
  - **TOOL-002-A: wsp_create_plan** (Lines 2186-2202) - Create project plan
  - **TOOL-002-B: wsp_create_task** (Lines 2204-2221) - Add tasks to plan
  - **TOOL-002-C: wsp_update_task** (Lines 2279-2288) - Update task status
  - **TOOL-002-D: wsp_get_plan** (Referenced in table line 2183)
  - **TOOL-002-E: wsp_list_tasks** (Referenced in table line 2184)
  - **TOOL-002-F: wsp_add_lesson_learned** (Not in main docs but exists)
  - **TOOL-002-G: wsp_get_task** (Not in main docs but exists)
  - **TOOL-002-H: wsp_delete_task** (Not in main docs but exists)
- **Cross-refs**: SETP-012 (orchestration workflow), SETP-018 (planning coordination)
- **Notes**: Core planning workflow documented. Additional functions may need extraction.

### TOOL-003: WorkspaceKnowledgeTools (Suite)
- **Lines**: 2317-2770
- **Content**: Persistent knowledge graph system for structured knowledge bases using entities, relations, and observations.
- **Structure**: Suite with multiple functions (needs subdirectory)
- **Functions**:
  - **TOOL-003-A: create_knowledge_graph** (Lines 2376-2384)
  - **TOOL-003-B: list_knowledge_graphs** (Referenced in table)
  - **TOOL-003-C: get_knowledge_graph** (Referenced in table)
  - **TOOL-003-D: create_entities** (Lines 2386-2417)
  - **TOOL-003-E: create_relations** (Lines 2420-2436)
  - **TOOL-003-F: add_observations** (Lines 2439-2452)
  - **TOOL-003-G: search_nodes** (Lines 2456-2461)
  - **TOOL-003-H: get_nodes** (Lines 2463-2467)
  - **TOOL-003-I: delete_entities** (Referenced in table)
  - **TOOL-003-J: delete_relations** (Referenced in table)
  - **TOOL-003-K: delete_observations** (Referenced in table)
- **Cross-refs**: TOOL-002 (comparison with planning tools)
- **Notes**: Extensive documentation with use cases, best practices, workflow patterns.

### TOOL-004: WorkspaceSequentialThinkingTools (Suite)
- **Lines**: 2771-3394
- **Content**: Sequential thinking processes for reasoning through complex problems, branching logic, and collaborative exploration.
- **Structure**: Suite with multiple functions (needs subdirectory)
- **Functions**:
  - **TOOL-004-A: create_thinking** (Lines 2825-2837)
  - **TOOL-004-B: add_thought** (Lines 2838-2867)
  - **TOOL-004-C: revise_thought** (Lines 2868-2881)
  - **TOOL-004-D: create_branch** (Lines 2882-2903)
  - **TOOL-004-E: get_thinking** (Referenced in table)
  - **TOOL-004-F: list_thinkings** (Referenced in table)
  - **TOOL-004-G: delete_thinking** (Referenced in table)
- **Cross-refs**: TOOL-002 (comparison - thinking to DESIGN, planning to IMPLEMENT), TOOL-003 (thinking to work through problem, knowledge graph to store findings)
- **Notes**: Detailed with when to use, best practices, workflow patterns, real-world example.

### TOOL-005: WorkspaceMetadataTools (Suite)
- **Lines**: 3397-3948
- **Content**: Runtime data storage system using .agent_c.meta.yaml - write, read, list keys functions.
- **Structure**: Suite with multiple functions (needs subdirectory)
- **Functions**:
  - **TOOL-005-A: workspace_write_meta** (Lines 3449-3503)
  - **TOOL-005-B: workspace_read_meta** (Lines 3504-3528)
  - **TOOL-005-C: workspace_get_meta_keys** (Lines 3529-3560)
- **Cross-refs**: FUND-011 (workspace metadata concept), FUND-009 (vs prompt_metadata)
- **Notes**: Extensive practical examples, reserved keys, agent tracking patterns, best practices.

### TOOL-006: AceProtoTools (Suite)
- **Lines**: 3951-3999
- **Content**: Multi-language code analysis toolkit (10+ languages) for structure extraction, entity targeting, public API filtering.
- **Structure**: Suite with multiple functions (needs subdirectory)
- **Functions**:
  - **TOOL-006-A: explore_code_file** (Lines 3968-3985)
  - **TOOL-006-B: get_code_summary** (Lines 3969-3981)
  - **TOOL-006-C: get_public_interface** (Line 3970)
  - **TOOL-006-D: get_entity_from_file** (Line 3971)
  - **TOOL-006-E: get_entity_source** (Line 3972)
  - **TOOL-006-F: get_entity_signature** (Line 3973)
  - **TOOL-006-G: get_entity_documentation** (Line 3974)
- **Cross-refs**: TOOL-008 (comparison with ReverseEngineeringTools)
- **Notes**: Table format documentation. Each function briefly described.

### TOOL-007: ReverseEngineeringTools (Suite)
- **Lines**: 4002-4240
- **Content**: Enterprise-grade .NET/VB requirements extraction system for legacy modernization. Two-pass analysis coordinated by recon agents.
- **Structure**: Suite with multiple functions (needs subdirectory)
- **Functions**:
  - **TOOL-007-A: analyze_tree** (Lines 4093-4137) - Directory tree analysis
  - **TOOL-007-B: analyze_source** (Lines 4141-4177) - Glob pattern analysis
  - **TOOL-007-C: query_analysis** (Lines 4181-4228) - Expert query system
  - Note: recon_oneshot, recon_revise_oneshot, recon_sql_oneshot, recon_answers_oneshot are specialized agents, not tool functions
- **Cross-refs**: TOOL-006 (comparison with AceProtoTools), SETP-013 (use case extraction), TECH-001 (Two-Pass Analysis System technique)
- **Notes**: Major tool suite. Contains reference to separate detailed doc. Two-Pass Analysis System (lines 4041-4088) should become TECH-001.

### TOOL-008: AgentCloneTools (Suite)
- **Lines**: 4245-4309
- **Content**: Self-delegation tools enabling agents to create clones for specific tasks. Context window preservation and parallel processing.
- **Structure**: Suite with multiple functions (needs subdirectory)
- **Functions**:
  - **TOOL-008-A: act_oneshot** (Lines 4249-4263) - Quick one-time tasks
  - **TOOL-008-B: act_chat** (Lines 4265-4286) - Extended clone sessions
- **Cross-refs**: SETP-011 (clone delegation framework), TECH-002 (delegation patterns)
- **Notes**: Contains process context explanation and three-layer persona structure info.

### TOOL-009: AgentTeamTools (Suite)
- **Lines**: 4360-4470
- **Content**: Collaboration with specialist agents (not clones). Working with other agents through oneshot and chat functions.
- **Structure**: Suite with multiple functions (needs subdirectory)
- **Functions**:
  - **TOOL-009-A: ateam_oneshot** (Lines 4364-4381) - Quick consultation with specialist
  - **TOOL-009-B: ateam_chat** (Lines 4382-4407) - Ongoing collaboration with specialist
- **Cross-refs**: TOOL-008 (comparison - clones vs team tools), SETP-014 (team collaboration)
- **Notes**: Clear distinction from clone tools documented.

### TOOL-010: Delegation Template Patterns (Documentation/Reference)
- **Lines**: 4481-5518
- **Content**: Complete delegation guide including template structure, breaking down sections, good vs bad examples, template variations, tool specification approaches, anti-patterns.
- **Structure**: Potentially standalone reference document OR technique
- **Cross-refs**: TOOL-008 (AgentCloneTools), TOOL-009 (AgentTeamTools), SETP-011 (clone delegation)
- **Notes**: **CLASSIFICATION QUESTION**: Is this a "tool" or a "technique"? Contains methodology/patterns (technique) but specifically about how to use delegation tools. Consider making TECH-002 or keeping as extended tool documentation.

---

## Category: Techniques (TECH-XXX)

### TECH-001: Two-Pass Analysis System
- **Lines**: 4041-4088 (currently in Tools section)
- **Content**: Methodology using recon_oneshot (Pass 1: basic analysis) and recon_revise_oneshot (Pass 2: enhanced cross-file analysis) for requirements extraction from legacy code.
- **Cross-refs**: TOOL-007 (ReverseEngineeringTools suite), recon_oneshot agent, recon_revise_oneshot agent
- **Notes**: **RECLASSIFICATION REQUIRED** - Currently in Section 3 (Tools) but describes methodology, not a tool function. Move to Techniques section.

### TECH-002: Delegation Template Patterns
- **Lines**: 4481-5518 (currently in Tools section)
- **Content**: Complete delegation methodology - template structure, what information comes from where, good vs bad examples, template variations for different scenarios, tool specification approaches, discovery-first pattern, anti-patterns.
- **Cross-refs**: TOOL-008 (AgentCloneTools), TOOL-009 (AgentTeamTools), SETP-011 (clone delegation framework)
- **Notes**: **POTENTIAL RECLASSIFICATION** - Currently positioned as tool documentation but contains extensive technique/methodology content. Could be TECH-002 or remain as extended tool reference.

### TECH-003: ASCII Tree Structures
- **Lines**: 5524-5574
- **Content**: Creating visual hierarchies using box-drawing characters in YAML multiline strings. When to use trees vs other formats.
- **Cross-refs**: SETP-003 (persona structure), FUND-010 (YAML basics)
- **Notes**: Documentation technique for agent personas.

### TECH-004: Workflow Documentation Formats
- **Lines**: 5577-5641
- **Content**: Four documentation formats - Numbered Lists (sequential), Protocol Blocks (detailed procedures), Decision Trees (branching logic), Tree Structures (hierarchies). Format selection guide.
- **Cross-refs**: TECH-003 (tree structures), SETP-003 (used in personas)
- **Notes**: Comprehensive format guide with examples.

---

## Items Requiring Restructuring

### 1. Two-Pass Analysis System → TECH-001
**Current Location**: Section 3 (Tools), Lines 4041-4088  
**New Location**: Section 4 (Techniques)  
**Reason**: Describes methodology for using ReverseEngineeringTools, not a concrete tool function  
**Action**:
- Move content to techniques section
- Assign ID TECH-001
- Create clear references to TOOL-007 (ReverseEngineeringTools)
- Add "Tools Required" section listing TOOL-007-A, TOOL-007-B, recon agents

### 2. Delegation Template Patterns → Consider TECH-002
**Current Location**: Section 3 (Tools), Lines 4481-5518  
**Current Status**: Part of "Collaboration Tools" section  
**Consideration**: 80% technique/methodology, 20% tool usage guide  
**Recommendation**: Either:
  - **Option A**: Reclassify as TECH-002 (preferred if focused on methodology)
  - **Option B**: Keep as extended documentation for TOOL-008/TOOL-009 but recognize it as technique-heavy
**Decision needed during transformation**

### 3. Tool Functions Missing Detailed Documentation
**Issue**: Several tool functions referenced in suite overviews but lack detailed documentation:
- TOOL-001 (WorkspaceTools): Only workspace_tree fully documented; read, write, ls, grep, mv, cp need details
- TOOL-002 (WorkspacePlanningTools): Additional functions mentioned but not detailed
- Other suites: Some functions in tables but no usage examples

**Action**:
- Extract documentation from system tool docs OR
- Create brief reference-style documentation for each function
- Ensure each function file has at least basic usage pattern

---

## Cross-Reference Matrix

| Item | References | Referenced By |
|------|-----------|---------------|
| **TECH-001** | TOOL-007 (ReverseEngineeringTools), TOOL-007-A (analyze_tree), TOOL-007-B (analyze_source), recon_oneshot agent, recon_revise_oneshot agent | None currently |
| **TECH-002** | TOOL-008 (AgentCloneTools), TOOL-009 (AgentTeamTools), SETP-011 (clone delegation) | Multiple agent patterns |
| **TECH-003** | SETP-003 (persona structure), FUND-010 (YAML basics) | TECH-004 (workflow formats) |
| **TECH-004** | TECH-003 (tree structures), SETP-003 (personas) | None |
| **TOOL-001** | SETP-010 (workspace organization), FUND-011 (metadata concept) | Multiple agent patterns, TECH-003 |
| **TOOL-002** | SETP-012 (orchestration), SETP-018 (planning coordination) | TOOL-003 (comparison), TOOL-004 (comparison) |
| **TOOL-003** | TOOL-002 (comparison with planning) | TOOL-004 (store findings) |
| **TOOL-004** | TOOL-002 (vs planning), TOOL-003 (vs knowledge graph) | None |
| **TOOL-005** | FUND-011 (metadata concept), FUND-009 (vs prompt_metadata) | Multiple agent patterns |
| **TOOL-006** | TOOL-007 (comparison) | FUND-002 (analyzing code units) |
| **TOOL-007** | TOOL-006 (comparison), SETP-013 (use case extraction), TECH-001 (methodology) | TECH-001 |
| **TOOL-008** | SETP-011 (delegation framework), TECH-002 (patterns) | TOOL-009 (comparison), SETP-014 |
| **TOOL-009** | TOOL-008 (comparison), SETP-014 (team collaboration) | TECH-002 (patterns) |
| **SETP-003** | SETP-002 (YAML structure), FUND-009 (prompt_metadata), FUND-010 (YAML basics) | SETP-004, SETP-005, SETP-006, SETP-007 |
| **FUND-009** | SETP-001 (agent config), SETP-002 (YAML) | FUND-011 (comparison), TOOL-005 (comparison) |
| **FUND-011** | FUND-009 (comparison), TOOL-001 (WorkspaceTools) | TOOL-005 (metadata tools) |

---

## Tool Suite Hierarchy Summary

### Hierarchical Suites (Need Subdirectories)

**TOOL-001: WorkspaceTools**
```
tool_001_workspace_tools.md (overview)
tool_001_workspace_tools/
├── tool_001_a_workspace_tree.md
├── tool_001_b_workspace_read.md
├── tool_001_c_workspace_write.md
├── tool_001_d_workspace_ls.md
├── tool_001_e_workspace_grep.md
├── tool_001_f_workspace_mv.md
└── tool_001_g_workspace_cp.md
```

**TOOL-002: WorkspacePlanningTools**
```
tool_002_workspace_planning_tools.md (overview)
tool_002_workspace_planning_tools/
├── tool_002_a_wsp_create_plan.md
├── tool_002_b_wsp_create_task.md
├── tool_002_c_wsp_update_task.md
├── tool_002_d_wsp_get_plan.md
├── tool_002_e_wsp_list_tasks.md
├── tool_002_f_wsp_add_lesson_learned.md
├── tool_002_g_wsp_get_task.md
└── tool_002_h_wsp_delete_task.md
```

**TOOL-003: WorkspaceKnowledgeTools**
```
tool_003_workspace_knowledge_tools.md (overview)
tool_003_workspace_knowledge_tools/
├── tool_003_a_create_knowledge_graph.md
├── tool_003_b_list_knowledge_graphs.md
├── tool_003_c_get_knowledge_graph.md
├── tool_003_d_create_entities.md
├── tool_003_e_create_relations.md
├── tool_003_f_add_observations.md
├── tool_003_g_search_nodes.md
├── tool_003_h_get_nodes.md
├── tool_003_i_delete_entities.md
├── tool_003_j_delete_relations.md
└── tool_003_k_delete_observations.md
```

**TOOL-004: WorkspaceSequentialThinkingTools**
```
tool_004_workspace_sequential_thinking_tools.md (overview)
tool_004_workspace_sequential_thinking_tools/
├── tool_004_a_create_thinking.md
├── tool_004_b_add_thought.md
├── tool_004_c_revise_thought.md
├── tool_004_d_create_branch.md
├── tool_004_e_get_thinking.md
├── tool_004_f_list_thinkings.md
└── tool_004_g_delete_thinking.md
```

**TOOL-005: WorkspaceMetadataTools**
```
tool_005_workspace_metadata_tools.md (overview)
tool_005_workspace_metadata_tools/
├── tool_005_a_workspace_write_meta.md
├── tool_005_b_workspace_read_meta.md
└── tool_005_c_workspace_get_meta_keys.md
```

**TOOL-006: AceProtoTools**
```
tool_006_aceproto_tools.md (overview)
tool_006_aceproto_tools/
├── tool_006_a_explore_code_file.md
├── tool_006_b_get_code_summary.md
├── tool_006_c_get_public_interface.md
├── tool_006_d_get_entity_from_file.md
├── tool_006_e_get_entity_source.md
├── tool_006_f_get_entity_signature.md
└── tool_006_g_get_entity_documentation.md
```

**TOOL-007: ReverseEngineeringTools**
```
tool_007_reverse_engineering_tools.md (overview)
tool_007_reverse_engineering_tools/
├── tool_007_a_analyze_tree.md
├── tool_007_b_analyze_source.md
└── tool_007_c_query_analysis.md
```

**TOOL-008: AgentCloneTools**
```
tool_008_agent_clone_tools.md (overview)
tool_008_agent_clone_tools/
├── tool_008_a_act_oneshot.md
└── tool_008_b_act_chat.md
```

**TOOL-009: AgentTeamTools**
```
tool_009_agent_team_tools.md (overview)
tool_009_agent_team_tools/
├── tool_009_a_ateam_oneshot.md
└── tool_009_b_ateam_chat.md
```

**TOOL-010: Delegation Template Patterns (if kept as tool documentation)**
```
tool_010_delegation_template_patterns.md (standalone reference)
```

---

## Content Gaps and Notes

### Documentation Completeness Issues

1. **WorkspaceTools (TOOL-001)**: Only workspace_tree fully documented. Functions read, write, ls, grep, mv, cp are mentioned but lack:
   - Detailed syntax
   - Parameter descriptions
   - Usage examples
   - Best practices
   
2. **Planning Tools (TOOL-002)**: Core functions documented, but additional functions (get_plan, list_tasks, lesson_learned, get_task, delete_task) mentioned without detail.

3. **Knowledge Graph Tools (TOOL-003)**: Well documented but some delete functions only mentioned in table.

4. **AceProtoTools (TOOL-006)**: Table format provides function list but detailed documentation minimal for some functions.

### Recommendations for Transformation

1. **Extract missing function documentation** from:
   - System tool documentation
   - Actual tool definitions
   - OR create brief reference-style documentation

2. **Clarify TECH-002 classification**: Decide whether "Delegation Template Patterns" is:
   - A technique (TECH-002) - preferred
   - Extended tool documentation (part of TOOL-008/009)

3. **Ensure Two-Pass Analysis System (TECH-001)** clearly shows:
   - Step-by-step process
   - Which tools are used at each step
   - Clear references to TOOL-007 functions
   - References to recon agents

4. **Validate all cross-references** during transformation:
   - Every TECH item lists tools required
   - Every TOOL item shows which techniques use it
   - Circular references are valid

---

## Transformation Priorities

### High Priority (Critical Path)

1. **TECH-001: Two-Pass Analysis System** - Reclassification needed
2. **TOOL-001 through TOOL-009** - Suite structures with function hierarchies
3. **SETP-003: Persona Structure Blueprint** - Large, complex, highly referenced
4. **FUND-001 through FUND-007** - Foundation concepts

### Medium Priority (Important but Straightforward)

5. **SETP-001, SETP-002** - Agent configuration fundamentals
6. **SETP-004, SETP-005, SETP-006** - Agent patterns and anti-patterns
7. **TECH-003, TECH-004** - Documentation techniques
8. **FUND-008 through FUND-011** - Additional concepts

### Lower Priority (Can be deferred)

9. **SETP-007 through SETP-018** - Additional setup guidelines (some may be consolidated)
10. **TOOL-010 or TECH-002 decision** - Delegation patterns classification

---

## Quality Validation Checklist

### Before Starting Transformation

- [✓] All major sections identified and mapped
- [✓] IDs assigned following sequential rules
- [✓] Tool hierarchies captured (suite → function relationships)
- [✓] Reclassifications identified (TECH-001)
- [✓] Cross-references documented
- [✓] Content gaps noted

### During Transformation

- [ ] Each file created follows template
- [ ] Cross-references use ID-first format
- [ ] Tool suite overview + directory structure correct
- [ ] Function IDs alphabetically ordered
- [ ] No content overlooked or duplicated

### After Transformation

- [ ] All cross-references validated
- [ ] HTML generation successful
- [ ] Navigation hierarchy displays correctly
- [ ] All tool suites show parent-child structure
- [ ] Techniques clearly reference tools used

---

**END OF CONTENT MAP**

