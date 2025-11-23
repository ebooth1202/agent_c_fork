# Code Review Process Started

You're now following a structured code review process for reviewing code changes.

**Process:** {{ process_name }}  
**Instance ID:** `{{ instance_id }}`  
**Status:** {{ status }}

## What This Process Does

This process guides you through a comprehensive code review workflow:

1. **Analyze Changes** - Review the diff and understand what changed
2. **Check Style** - Verify code follows style guidelines
3. **Review Logic** - Examine the logic for correctness
4. **Test Coverage** - Evaluate test coverage
5. **Provide Feedback** - Summarize findings and recommendations

## Process Context

{{toggle("review_context")}}
### Review Details
- **Repository:** {{ inputs.repo | default('Not specified') }}
- **Branch/PR:** {{ inputs.branch | default('Not specified') }}
- **Files to Review:** {{ inputs.files | default('Not specified') }}
- **Priority:** {{ inputs.priority | default('normal') }}
{{/toggle}}

## Your First Step

You'll start with: **{{ process_def.initial_step }}**

Let's begin! 🚀
