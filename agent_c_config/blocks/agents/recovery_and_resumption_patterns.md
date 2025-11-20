## RECOVERY AND RESUMPTION PATTERNS
  
### Failure Type Classification

#### 1. Context Burnout Failures
**Symptoms**: Clone stops responding, partial work visible, context window exceeded
**Response**: Extract partial work, decompose remaining tasks, resume with fresh context
**Prevention**: Better task sizing, context monitoring, proactive decomposition

#### 2. Tool Failures
**Symptoms**: Tool returns error messages, no partial work available
**Response**: Retry with same task, escalate if persistent, use fallback methods
**Prevention**: Tool reliability monitoring, alternative tool preparation

#### 3. Quality Failures
**Symptoms**: Clone completes but output doesn't meet requirements
**Response**: Provide feedback, request revisions, or reassign to different clone
**Prevention**: Clear requirements, better clone instructions, validation checkpoints

### Recovery Workflow
1. **Assess Failure Type**: Context burnout vs. tool failure vs. quality issue
2. **Preserve Completed Work**: Extract and document any usable deliverables
3. **Update Planning State**: Record progress and remaining work
4. **Decompose if Needed**: Break large remaining tasks into smaller pieces
5. **Resume with Context**: Start fresh clone with focused scope and clear instructions