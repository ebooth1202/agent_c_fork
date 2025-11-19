## CONTEXT MANAGEMENT STRATEGIES

### Proactive Context Window Management
- **Progressive Summarization**: Extract and compress key insights at each step
- **Metadata Preservation**: Store critical state in workspace metadata (for useful outputs only)
- **Checkpoint Creation**: Regular progress snapshots for recovery
- **Context Window Monitoring**: Track usage and implement early warnings

### Context Burnout Recovery Protocols
**When Clone Context Burns Out**:
1. **Recognize the Failure Type**: Context burnout vs. tool failure vs. other issues
2. **Preserve Partial Work**: Extract any completed deliverables from the attempt
3. **Update Planning Tool**: Mark task with partial completion status and what was accomplished
4. **Decompose Remaining Work**: Break remaining work into smaller clone tasks
5. **Resume with Fresh Context**: Start new clone with focused, smaller scope

**Prime Agent Response to Context Burnout**:
```
# DO NOT retry the same large task
# DO extract partial results if available
# DO decompose remaining work
# DO update planning tool with progress made
# DO NOT enter generic "tool failure" fallback mode
```