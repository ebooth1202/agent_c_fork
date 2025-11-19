# TECH-001: Two-Pass Analysis System

**Category**: Techniques  
**ID**: TECH-001

## Overview

The Two-Pass Analysis System is a sophisticated methodology for extracting requirements and understanding legacy codebases through progressive analysis. It uses specialized recon agents to perform file-by-file basic analysis followed by cross-file relationship mapping.

## When to Use This Technique

**✅ Ideal For:**
- Legacy codebase analysis where documentation is minimal or outdated
- Requirements extraction from existing systems
- Understanding complex business logic embedded in code
- Modernization projects requiring comprehensive understanding
- Reverse engineering .NET/VB applications

**❌ Not Suitable For:**
- Simple codebases with clear documentation
- Greenfield projects (new development)
- Quick code scans or surface-level analysis

## Tools & Resources Used

This technique leverages:

- **ReverseEngineeringTools** - Enterprise-grade .NET/VB requirements extraction system
  - **analyze_tree** - Directory tree analysis for initial reconnaissance
  - **analyze_source** - Glob pattern analysis for source code files
  - **query_analysis** - Expert query system for specific questions about analyzed code
- **Agent: recon_oneshot** - Performs Pass 1 basic analysis
- **Agent: recon_revise_oneshot** - Performs Pass 2 enhanced cross-file analysis
- **Agent: recon_sql_oneshot** - Specialized SQL/database analysis
- **Agent: recon_answers_oneshot** - Query expert for specific questions

## Step-by-Step Process

### Pass 1: Basic Analysis (recon_oneshot)

**Objective**: File-by-file basic code structure extraction

**What it does**: Extracts foundational information from each source file independently

```
For each source file:
├─ Metadata and architecture classification
├─ Code structure (classes, methods, properties)
├─ Initial business domain analysis
├─ Preliminary requirements extraction
└─ Saves to: //workspace/.scratch/analyze_source/basic/
```

**Analysis Focus**:
- What components exist in this file?
- What business entities are represented?
- What validation rules are present?
- What workflows are implemented?

**Output**: Individual analysis files for each source file containing basic structure and initial requirements.

**Validation**: Verify that basic analysis files exist for all target source files and contain structural information.

---

### Pass 2: Enhanced Analysis (recon_revise_oneshot)

**Objective**: Cross-file relationship and workflow mapping

**What it does**: Reviews Pass 1 results and maps relationships across files

```
For each analyzed file:
├─ Reviews Pass 1 analysis
├─ Maps cross-file dependencies
├─ Traces multi-file workflows
├─ Completes entity relationships
├─ Enhances business rule context
└─ Saves to: //workspace/.scratch/analyze_source/enhanced/
```

**Analysis Focus**:
- How do files work together?
- What are the complete business processes?
- Where do workflows cross file boundaries?
- What are the full entity definitions?

**Output**: Enhanced analysis files that include cross-file relationships, complete workflow traces, and comprehensive business rule documentation.

**Validation**: Verify that enhanced analysis captures relationships and workflows that span multiple files.

---

### Additional Specialized Analysis

**SQL Analysis (recon_sql_oneshot)**: Analyzes database objects referenced by application code
- Database schema analysis
- Stored procedure extraction
- Query pattern documentation

**Query Expert (recon_answers_oneshot)**: Answers specific questions about analyzed codebase
- Targeted information retrieval
- Specific pattern identification
- Clarification of analysis results

## Workflow Diagram

```
Initial Reconnaissance
    ↓
Pass 1: Basic Analysis (recon_oneshot)
    ├── File-by-file structure extraction
    ├── Basic business domain analysis
    └── Output: //workspace/.scratch/analyze_source/basic/
        ↓
Pass 2: Enhanced Analysis (recon_revise_oneshot)
    ├── Cross-file relationship mapping
    ├── Complete workflow tracing
    ├── Enhanced business context
    └── Output: //workspace/.scratch/analyze_source/enhanced/
        ↓
Specialized Analysis (Optional)
    ├── SQL Analysis (recon_sql_oneshot)
    └── Query Expert (recon_answers_oneshot)
        ↓
Requirements Synthesis
```

## Examples

### Example 1: Legacy VB.NET Business Application

**Context**: Modernizing a 15-year-old VB.NET application with minimal documentation

**Application**:
1. **Pass 1** analyzed 150 VB.NET files extracting classes, methods, and basic business logic
2. **Pass 2** mapped cross-file workflows revealing complex order processing spanning 12 files
3. **SQL Analysis** documented 45 stored procedures and their relationships to application code
4. **Query Expert** answered specific questions about authentication and authorization patterns

**Outcome**: Complete requirements document showing 23 distinct business processes and their implementation details

**Lessons**: Pass 2 was critical for understanding workflows - Pass 1 alone would have missed 60% of business logic relationships

---

### Example 2: Database-Heavy Application Analysis

**Context**: Understanding data access patterns for modernization planning

**Application**:
1. **Pass 1** identified data access code across application layers
2. **SQL Analysis** extracted and documented all database objects
3. **Pass 2** traced complete data flow from UI through business logic to database
4. **Query Expert** answered questions about transaction boundaries and error handling

**Outcome**: Comprehensive data architecture documentation supporting modernization decisions

**Lessons**: Combined SQL analysis with two-pass approach revealed critical transaction patterns not evident in source code alone

## Best Practices

**Sequential Execution**: Always complete Pass 1 for all files before starting Pass 2
- Pass 2 depends on Pass 1 results for cross-file analysis
- Attempting concurrent passes leads to incomplete relationship mapping

**Scope Definition**: Define clear file scope before starting analysis
- Use directory patterns (e.g., `//workspace/BusinessApp/**/*.vb`)
- Avoid analyzing generated or third-party code unless necessary

**Output Organization**: Maintain clear separation between Pass 1 and Pass 2 outputs
- Basic analysis: `//workspace/.scratch/analyze_source/basic/`
- Enhanced analysis: `//workspace/.scratch/analyze_source/enhanced/`
- This separation supports review and validation

**Progressive Understanding**: Use Pass 1 results to guide Pass 2 focus
- Identify areas of complexity in Pass 1 for deeper Pass 2 analysis
- Prioritize high-value workflows for enhanced analysis

**Specialized Analysis Timing**: Run specialized analysis after Pass 2 when you have questions
- SQL analysis complements code analysis
- Query expert most valuable after initial understanding established

## Common Pitfalls

### Pitfall 1: Skipping Pass 1 for "Simple" Code

**Symptom**: Missing foundational structure makes Pass 2 analysis incomplete  
**Cause**: Assumption that code is simple enough to skip basic analysis  
**Solution**: Always perform Pass 1 - it establishes baseline even for simple code

### Pitfall 2: Analyzing Too Broad a Scope

**Symptom**: Analysis takes excessive time and produces overwhelming output  
**Cause**: Including unnecessary files (generated code, third-party libraries)  
**Solution**: Use targeted glob patterns focusing on application code only

### Pitfall 3: Not Using Query Expert for Clarification

**Symptom**: Uncertainties remain after Pass 2 completion  
**Cause**: Treating analysis as final without follow-up questions  
**Solution**: Use recon_answers_oneshot to clarify specific patterns or logic

## Success Criteria

Analysis is successful when:
- ✅ All targeted source files have Pass 1 basic analysis
- ✅ Pass 2 enhanced analysis captures cross-file relationships
- ✅ Business workflows are traceable across file boundaries
- ✅ Entity definitions are complete including relationships
- ✅ Validation rules and business logic are documented
- ✅ Output is organized and accessible for requirements synthesis

## Related Tools

- **ReverseEngineeringTools** - The primary tool suite for this technique
  - **analyze_tree** - Initial directory reconnaissance
  - **analyze_source** - Core analysis function
  - **query_analysis** - Follow-up queries

## Related Techniques

- **TECH-004: Delegation Template Patterns** - How to delegate analysis phases to specialists

## Prerequisites

- Understanding of the codebase language (.NET/VB recommended for this technique)
- Access to complete source code
- Workspace organization for analysis outputs
