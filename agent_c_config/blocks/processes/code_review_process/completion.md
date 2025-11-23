# Code Review Complete! 🎉

You've successfully completed the code review process.

**Process:** {{ process_name }}  
**Instance ID:** `{{ instance_id }}`  
**Duration:** {{ started_at }} → {{ completed_at }}

## Review Summary

**Steps Completed:** {{ progress.completed }}

{% if outputs %}
## Key Findings

{% if outputs.files_changed %}
- **Files Changed:** {{ outputs.files_changed }}
{% endif %}
{% if outputs.scope %}
- **Scope:** {{ outputs.scope }}
{% endif %}
{% if outputs.style_issues %}
- **Style Issues:** {{ outputs.style_issues }} ({{ outputs.style_severity | default('unknown') }} severity)
{% endif %}
{% if outputs.logic_issues %}
- **Logic Issues:** {{ outputs.logic_issues }}
{% endif %}
{% if outputs.test_coverage %}
- **Test Coverage:** {{ outputs.test_coverage }}
{% endif %}
{% endif %}

## Next Steps

The code review is complete. You can now:
- Provide a summary to the user
- Create review comments or suggestions
- Approve or request changes on the PR
- Document findings in a review report

{{toggle("full_review_details")}}
### Complete Review Data

**All Outputs:**
```json
{{ outputs | tojson }}
```

**Completed Steps:**
{% for step in completed_steps %}
- ✓ {{ step }}
{% endfor %}

**Process Context:**
{{ context_vars | tojson }}
{{/toggle}}

---

*Review process completed at {{ completed_at }}*
