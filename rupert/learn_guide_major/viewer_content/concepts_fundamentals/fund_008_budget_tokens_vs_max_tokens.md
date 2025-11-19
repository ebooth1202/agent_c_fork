# FUND-008: Understanding budget_tokens vs max_tokens

**Category**: Concepts & Fundamentals  
**ID**: FUND-008

## Overview

Detailed explanation of thinking budget (budget_tokens) vs response length (max_tokens), their relationship, cost implications, and when to adjust each parameter.

## Content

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

## Related Concepts

- **SETP-001: Agent Configuration** - How these parameters fit in agent YAML
- **SETP-002: YAML File Anatomy** - Understanding agent_params structure
