# SETP-016: budget_tokens vs max_tokens

**Category**: Agent Setup  
**ID**: SETP-016

## Overview

Understanding the difference between `budget_tokens` and `max_tokens` is critical for configuring agent behavior and managing costs. These two parameters control different aspects of agent operation and have significant implications.

## Content

### The Two Token Parameters

```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000        # Thinking budget (reasoning models only)
  max_tokens: 16000           # Response length limit (all models)
```

## budget_tokens: Thinking Budget

### What It Is

**budget_tokens** controls how much the agent can "think" internally before responding.

- **Only applies to**: `claude_reasoning` type agents (extended thinking models)
- **Purpose**: Limits internal reasoning capacity
- **Not visible to user**: Thinking happens behind the scenes
- **Cost driver**: More thinking = more cost

### How It Works

When you set `budget_tokens: 20000`:
- Agent can use UP TO 20,000 tokens for internal reasoning
- Agent decides how much to use (may use less)
- User never sees these thinking tokens directly
- Thinking tokens are consumed first, then response tokens

### Common Values

| Value | Usage | Typical Agent Type |
|-------|-------|-------------------|
| 10000 | Light thinking | Simple assistants |
| 15000 | Moderate thinking | Standard specialists |
| 20000 | Standard thinking | Most agents (default) |
| 30000 | Heavy thinking | Complex orchestrators |
| 40000+ | Very heavy thinking | Rare, specific use cases |

### When to Adjust budget_tokens

**Increase** (30000+) when:
- Agent needs deep analysis before responding
- Complex decision-making required
- Orchestrator managing complex workflows

**Decrease** (10000-15000) when:
- Simple, straightforward tasks
- Speed more important than deep reasoning
- Cost optimization needed

## max_tokens: Response Length Limit

### What It Is

**max_tokens** controls the maximum length of the agent's visible response.

- **Applies to**: ALL agents (reasoning and default types)
- **Purpose**: Limits response length
- **Visible to user**: This is what user sees
- **Cost driver**: Longer responses = more cost

### How It Works

When you set `max_tokens: 16000`:
- Agent's response can be UP TO 16,000 tokens
- Agent stops when hitting this limit
- This is the visible output user receives
- Separate from thinking budget

### Common Values

| Value | Usage | Typical Agent Type |
|-------|-------|-------------------|
| 8000 | Short responses | Assistants, validators |
| 16000 | Standard responses | Most agents (default) |
| 32000 | Long responses | Documentation generators |
| 64000 | Very long responses | Comprehensive reports |

### When to Adjust max_tokens

**Increase** (32000+) when:
- Agent generates comprehensive documents
- Long-form analysis required
- Multiple deliverables in single response

**Decrease** (8000) when:
- Agent should be concise
- Quick responses preferred
- Cost optimization needed

## Key Differences

| Aspect | budget_tokens | max_tokens |
|--------|--------------|-----------|
| **What** | Thinking capacity | Response length |
| **Visibility** | Internal (not shown to user) | External (user sees this) |
| **Applies to** | Reasoning models only | All models |
| **Controls** | How much agent thinks | How much agent writes |
| **Cost impact** | Thinking token charges | Output token charges |
| **Usage** | Agent decides (up to limit) | Hard cutoff at limit |

## How They Work Together

### Example Scenario

```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 16000
```

**What happens when agent runs:**

1. **Thinking Phase** (uses budget_tokens):
   - Agent receives prompt
   - Agent thinks through problem internally
   - Uses up to 20,000 tokens thinking
   - User doesn't see this

2. **Response Phase** (uses max_tokens):
   - Agent formulates response based on thinking
   - Writes visible output
   - Stops at 16,000 tokens maximum
   - User sees this output

3. **Total Cost**:
   - Thinking tokens (however many used ≤ 20,000)
   - Plus response tokens (however many used ≤ 16,000)

## Visual Representation

```
User sends prompt
        ↓
┌─────────────────────────┐
│  Thinking Phase         │  ← budget_tokens: 20000
│  (Internal reasoning)   │    (Not visible to user)
│  Uses ~15,000 tokens    │    (Cost incurred)
└─────────────────────────┘
        ↓
┌─────────────────────────┐
│  Response Phase         │  ← max_tokens: 16000
│  (Visible output)       │    (User sees this)
│  Uses ~12,000 tokens    │    (Cost incurred)
└─────────────────────────┘
        ↓
User receives response

Total cost: ~15,000 thinking + ~12,000 output = ~27,000 tokens
```

## Cost Implications

### Total Token Usage

For reasoning agents:
```
Total tokens = Thinking tokens used + Response tokens used
```

**Example**:
- budget_tokens: 20000 (uses 15,000)
- max_tokens: 16000 (uses 12,000)
- **Total cost**: 27,000 tokens worth of API calls

### Budget vs Usage

Important: **budget_tokens is a LIMIT, not usage**

The agent uses as many thinking tokens as it needs (up to the budget):
- Budget: 20000
- Actual usage: Might be 5000, 15000, or 20000
- You're charged for actual usage, not budget

## Non-Reasoning Agents

For `claude_default` type agents:

```yaml
agent_params:
  type: "claude_default"
  max_tokens: 16000        # budget_tokens not applicable
```

**No budget_tokens**:
- Default models don't have extended thinking
- Only max_tokens matters
- Response is generated directly

## Practical Examples

### Example 1: Standard Specialist

```yaml
key: "aria_workflow_architect"
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000        # Standard thinking for analysis
  max_tokens: 16000           # Standard response length
```

**Rationale**:
- Needs thinking for code analysis
- Standard response length sufficient for deliverables

### Example 2: Complex Orchestrator

```yaml
key: "douglas_legacyapp_orchestrator"
agent_params:
  type: "claude_reasoning"
  budget_tokens: 30000        # More thinking for coordination
  max_tokens: 16000           # Standard response for delegation
```

**Rationale**:
- Higher thinking budget for complex orchestration decisions
- Response length standard (delegation messages are concise)

### Example 3: Documentation Generator

```yaml
key: "doc_generator"
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000        # Standard thinking
  max_tokens: 64000           # Very long responses for docs
```

**Rationale**:
- Standard thinking sufficient
- High max_tokens for comprehensive documentation output

### Example 4: Simple Assistant

```yaml
key: "quick_helper"
agent_params:
  type: "claude_reasoning"
  budget_tokens: 10000        # Light thinking for simple tasks
  max_tokens: 8000            # Concise responses
```

**Rationale**:
- Lower thinking budget for speed and cost
- Lower max_tokens encourages conciseness

## Common Configuration Mistakes

### Mistake 1: Assuming High Budget = High Cost Always

❌ **Wrong thinking**: "budget_tokens: 20000 = expensive"

✅ **Correct understanding**: 
- Budget is a LIMIT
- Agent uses what it needs
- Might only use 5,000 of the 20,000 budget

### Mistake 2: Confusing budget_tokens with Response Length

❌ **Wrong**: "I want long responses, so increase budget_tokens"

✅ **Correct**: "I want long responses, so increase max_tokens"
- budget_tokens = thinking capacity
- max_tokens = response length

### Mistake 3: Using budget_tokens with Default Models

❌ **Wrong**:
```yaml
agent_params:
  type: "claude_default"
  budget_tokens: 20000        # Doesn't apply!
```

✅ **Correct**:
```yaml
agent_params:
  type: "claude_default"
  max_tokens: 16000           # Only this matters for default
```

### Mistake 4: Setting Both Too Low

❌ **Wrong**:
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 5000         # Too low for complex thinking
  max_tokens: 4000            # Too low for useful responses
```

Result: Agent can't think through problems or provide complete responses.

## Best Practices

### 1. Start with Standards

Default configuration works well for most agents:
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 16000
```

### 2. Adjust Based on Role

- **Orchestrators**: Consider higher budget_tokens (30000)
- **Specialists**: Standard works well (20000)
- **Assistants**: Standard or lower (10000-20000)
- **Doc Generators**: Increase max_tokens (32000-64000)

### 3. Monitor and Tune

- Start with defaults
- Monitor agent performance
- Adjust if agent seems constrained
- Balance capability vs. cost

### 4. Consider Use Case

**Need deep analysis?** → Higher budget_tokens  
**Need comprehensive output?** → Higher max_tokens  
**Need speed and efficiency?** → Lower both  
**Need cost optimization?** → Lower budget_tokens first

## Related Items

- **SETP-003: YAML File Anatomy** - Where these parameters go
- **SETP-015: Agent Type Patterns** - Typical configs by agent type
- **SETP-017: Token Cost Implications** - Understanding cost impact
- **SETP-018: Common Configurations** - Standard config patterns
