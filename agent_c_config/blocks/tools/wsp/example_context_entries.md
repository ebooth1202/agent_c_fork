## Example Context Entries

**Good Context Example:**
```
Update session-api.js to use v2 endpoints per the migration guide
(//api/docs/api_v2/migration_guide.md). Key changes:
- Replace /api/v1/sessions with /api/v2/sessions
- Update response handling for new pagination format
- Add agent configuration methods per v2 spec
- Ensure backward compatibility during transition
Testing: Use existing test patterns from config-api.test.js
Risk: Session creation flow is critical - test thoroughly
```

**Poor Context Example:**
```
Update the session API for v2
```