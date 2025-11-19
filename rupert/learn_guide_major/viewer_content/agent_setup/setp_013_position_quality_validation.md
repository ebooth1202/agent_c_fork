# SETP-013: Position 6 - Quality & Validation

**Category**: Agent Setup  
**ID**: SETP-013

## Overview

Position 6 establishes quality standards, validation protocols, and success criteria. It defines how the agent ensures its work meets requirements and when work is considered complete.

## Content

### What Position 6 Is

Quality & Validation covers:
- **Quality gates**: Critical validation points
- **Validation checklists**: Self-assessment criteria
- **Success criteria**: Definition of done
- **Quality metrics**: Measureable standards
- **Self-validation protocols**: How agent checks its own work

### Common Sections

**For All Agents**:
- Validation checklist
- Success criteria

**For Orchestrators** (Heavy emphasis):
- Multi-level validation system
- Quality gate enforcement
- Specialist deliverable validation
- Phase completion criteria

**For Specialists** (Moderate emphasis):
- Self-validation checklist
- Deliverable format compliance
- What orchestrator will check

**For Validators** (Heavy emphasis):
- Validation methodology
- Pass/fail criteria
- Quality metrics
- Rejection protocols

### Heading Pattern

Use `##` (H2) for major quality frameworks:

```yaml
## Quality Gates and Validation Framework

## Validation Checklist

## Success Criteria
```

## Orchestrator Example

```yaml
## Quality Gates and Validation Framework

### Three-Level Validation System

**Level 1: Task Completion Validation** (After each specialist task)

1. Review specialist's completion report
2. Verify deliverable files exist at specified paths
3. Check format and structure match requirements
4. Use ThinkTools to assess quality and completeness
5. Provide feedback or sign off

**Validation Decision Tree**:
```
Deliverable received
├─ Files exist at specified paths?
│   ├─ YES → Continue
│   └─ NO → Reject, request correction
│
├─ Format matches specification?
│   ├─ YES → Continue
│   └─ NO → Provide specific format feedback
│
├─ Content complete and accurate?
│   ├─ YES → Sign off
│   └─ NO → Request revisions with specific guidance
```

**Level 2: Phase Completion Validation** (End of each phase)

1. All phase tasks completed and signed off
2. Cross-reference validation across deliverables
3. Completeness check against phase objectives
4. Use ThinkTools for comprehensive quality assessment

**Level 3: Project Completion Validation** (Final)

1. All phases complete and validated
2. All deliverables integrated and consistent
3. Final quality assessment against project goals
4. Prepare handoff documentation

### Quality Gate Criteria

**For Feature Extraction (Rex's work)**:
- [ ] All source files analyzed
- [ ] FET IDs sequential (FET-001, FET-002, ...)
- [ ] Each feature has source file citation
- [ ] Business language (not technical jargon)
- [ ] Format matches template exactly

**For Workflow Extraction (Aria's work)**:
- [ ] Use cases mapped to features (realizes links)
- [ ] UC IDs sequential (UC-001, UC-002, ...)
- [ ] All use cases have actors and goals
- [ ] Activities properly nested under use cases
- [ ] Cross-reference map complete

### Feedback Protocol

**When Providing Feedback**:

```markdown
Validation Feedback: [Specialist Name] - [Deliverable]

Status: Needs Revision

Issues Identified:
1. [Specific issue with location/example]
2. [Another issue with guidance]

Required Changes:
- [Clear action item]
- [Another action item]

Quality Criteria:
[Reference specific criteria from requirements]
```
```

## Specialist Example

```yaml
## Quality & Validation

### Self-Validation Checklist

Before reporting completion, verify:

**Completeness**:
- [ ] All major workflows identified and documented
- [ ] All use cases have feature realization mappings
- [ ] Cross-reference sections complete
- [ ] No placeholder text or TODOs remaining

**Quality**:
- [ ] All UC IDs sequential with no gaps (UC-001, UC-002, ...)
- [ ] Business language used, not technical jargon
- [ ] No invented or assumed workflows - evidence-based only
- [ ] Each use case has clear actor and goal
- [ ] Activities properly structured under use cases

**Format Compliance**:
- [ ] Follows template structure exactly
- [ ] All required sections present
- [ ] Markdown formatting correct
- [ ] File saved to exact path specified

### What Douglas Will Validate

Expect Douglas to check:
1. **Format adherence**: Template compliance
2. **Feature mappings**: All UC to FET links valid
3. **Sequential IDs**: No gaps or duplicates
4. **Business language**: User-facing, not technical
5. **Completeness**: All major workflows captured

### Quality Decision Tree

```
Before Reporting Complete:
│
├─ Have you checked all UC IDs are sequential?
│   ├─ NO → Review and fix
│   └─ YES → Continue
│
├─ Do all use cases have feature mappings?
│   ├─ NO → Add missing mappings
│   └─ YES → Continue
│
├─ Is all content evidence-based (from code)?
│   ├─ NO → Remove assumptions, cite sources
│   └─ YES → Ready to report
```
```

## Validator Example

```yaml
## Quality Standards and Validation Methodology

### Validation Approach

**Step 1: Format Validation**
- Check file structure matches template
- Verify all required sections present
- Validate ID formats (FET-XXX, UC-XXX)
- Check markdown syntax

**Step 2: Content Validation**
- Verify all IDs sequential, no gaps
- Check cross-references valid
- Validate evidence citations present
- Ensure business language (not technical)

**Step 3: Completeness Validation**
- Compare against source analysis
- Check for missing workflows/features
- Verify depth of coverage appropriate
- Assess comprehensiveness

### Pass/Fail Criteria

**Automatic Fail Conditions**:
- Missing required sections
- Non-sequential IDs
- Placeholder text present
- No source citations
- Technical jargon instead of business language

**Pass Requirements**:
- ✅ All format criteria met
- ✅ All content criteria met
- ✅ Completeness criteria met
- ✅ Quality criteria met

### Validation Report Format

```markdown
## Validation Report: [Deliverable Name]

**Validator**: Vera  
**Date**: [Date]  
**Status**: PASS / NEEDS REVISION / FAIL

### Format Validation
- [ ] Template structure: PASS / FAIL
- [ ] Required sections: PASS / FAIL
- [ ] ID formats: PASS / FAIL

### Content Validation
- [ ] Sequential IDs: PASS / FAIL
- [ ] Cross-references: PASS / FAIL
- [ ] Evidence citations: PASS / FAIL
- [ ] Business language: PASS / FAIL

### Completeness Validation
- [ ] Coverage: PASS / FAIL
- [ ] Depth: PASS / FAIL

### Overall Assessment
[Summary and recommendation]

### Required Changes (if applicable)
1. [Specific issue to fix]
2. [Another issue]
```
```

## Best Practices

### 1. Specific, Measurable Criteria

✅ **Good**:
```yaml
- [ ] All UC IDs sequential (UC-001, UC-002, ...) with no gaps
- [ ] Each use case has exactly one actor and one goal statement
- [ ] All "realizes" links reference valid FET IDs from features.md
```

❌ **Too Vague**:
```yaml
- [ ] Use cases look good
- [ ] Format seems right
- [ ] Quality is acceptable
```

### 2. Decision Trees for Validation

Help agents make validation decisions:

```yaml
Validation Decision:
├─ Critical errors present?
│   ├─ YES → FAIL (return for revision)
│   └─ NO → Continue
│
├─ Minor issues present?
│   ├─ YES → NEEDS REVISION (provide feedback)
│   └─ NO → PASS
```

### 3. Reference External Standards

Link to specific requirements:

```yaml
**Format Compliance**:
Must match template at: //legacyapp/reference_schema/use_case_template.md
```

### 4. Provide Examples

Show what good looks like:

```yaml
### Good Example:

```markdown
## UC-001: Process Insurance Claim

**Actor**: Claims Adjuster  
**Goal**: Process submitted insurance claim

**Realizes**: FET-012, FET-015
```

### Bad Example (Missing actor/goal):

```markdown
## UC-001: Claims Processing

This use case handles claims.
```
```

## Quality Emphasis by Agent Type

### Orchestrator: Heavy Emphasis

- Multi-level validation system
- Quality gate enforcement
- Detailed validation criteria
- **Typical length**: 100-200 lines

### Specialist: Moderate Emphasis

- Self-validation checklist
- What orchestrator checks
- Quality criteria awareness
- **Typical length**: 50-100 lines

### Validator: Heavy Emphasis

- Comprehensive validation methodology
- Pass/fail criteria
- Validation report formats
- **Typical length**: 150-250 lines

## Common Pitfalls

❌ **No Success Criteria**: Agent doesn't know when done  
✅ **Clear Definition**: Specific checklist of completion criteria

❌ **Vague Quality Standards**: "Make it good"  
✅ **Measurable Standards**: "All IDs sequential, no gaps"

❌ **Missing Self-Checks**: No validation before reporting  
✅ **Self-Validation**: Checklist to run before completion

❌ **No Quality Decision Trees**: Unclear when to pass/fail  
✅ **Decision Framework**: Clear logic for validation outcomes

## Quality Checklist

Position 6 should include:

- [ ] Validation checklist with specific criteria
- [ ] Success criteria (definition of done)
- [ ] Quality metrics or standards
- [ ] Self-validation protocols
- [ ] Decision trees for quality decisions (if applicable)
- [ ] Examples of good vs bad (if helpful)
- [ ] Reference to external standards (if applicable)

## Related Items

- **SETP-007: Persona Structure Blueprint** - Overall 7-position model
- **SETP-012: Position 5 - Collaboration Patterns** - Previous position
- **SETP-014: Position 7 - Professional Personality** - Next position
- **SETP-015: Agent Type Patterns** - How quality emphasis varies
