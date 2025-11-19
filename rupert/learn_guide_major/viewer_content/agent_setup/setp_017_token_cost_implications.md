# SETP-017: Token Cost Implications

**Category**: Agent Setup  
**ID**: SETP-017

## Overview

Understanding token costs is essential for making informed decisions about agent configuration. This guide explains how different configuration choices impact costs and provides strategies for optimization.

## Content

### Cost Components

For `claude_reasoning` agents, costs come from:
1. **Input tokens**: Your prompt to the agent
2. **Thinking tokens**: Internal reasoning (budget_tokens)
3. **Output tokens**: Agent's visible response (max_tokens)

For `claude_default` agents:
1. **Input tokens**: Your prompt
2. **Output tokens**: Agent's response

### Token Pricing (Typical)

**Note**: These are approximate ratios for illustration. Check current Anthropic pricing for exact costs.

| Model | Input | Output | Thinking (Cache Write) | Thinking (Cache Read) |
|-------|-------|--------|----------------------|---------------------|
| Claude Sonnet | 1x | 5x | 1.25x | 0.1x |
| Claude Opus | 4x | 20x | 5x | 0.4x |

**Key insight**: Output and thinking tokens cost more than input tokens.

## Cost Calculation Examples

### Example 1: Standard Specialist Interaction

**Configuration**:
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 16000
model_id: "claude-sonnet-4-5"
```

**Actual Usage** (example):
- Input: 5,000 tokens (persona + prompt)
- Thinking: 15,000 tokens (used of 20,000 budget)
- Output: 12,000 tokens (used of 16,000 max)

**Relative Cost**:
```
Input:    5,000 × 1x   =  5,000 units
Thinking: 15,000 × 1.25x = 18,750 units
Output:   12,000 × 5x   = 60,000 units
────────────────────────────────────
Total:                    83,750 units
```

**Cost breakdown**:
- Input: 6% of total
- Thinking: 22% of total
- Output: 72% of total

**Key takeaway**: Output tokens are the biggest cost driver.

### Example 2: High-Thinking Orchestrator

**Configuration**:
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 30000        # Higher for complex decisions
  max_tokens: 16000
model_id: "claude-sonnet-4-5"
```

**Actual Usage**:
- Input: 8,000 tokens (large persona + delegation context)
- Thinking: 25,000 tokens (complex orchestration decisions)
- Output: 8,000 tokens (concise delegation messages)

**Relative Cost**:
```
Input:    8,000 × 1x   =  8,000 units
Thinking: 25,000 × 1.25x = 31,250 units
Output:   8,000 × 5x   = 40,000 units
────────────────────────────────────
Total:                    79,250 units
```

**Cost breakdown**:
- Input: 10% of total
- Thinking: 39% of total
- Output: 51% of total

**Key takeaway**: Higher thinking changes cost distribution, but output still dominates.

### Example 3: Documentation Generator

**Configuration**:
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 64000           # Very high for comprehensive docs
model_id: "claude-sonnet-4-5"
```

**Actual Usage**:
- Input: 6,000 tokens
- Thinking: 12,000 tokens
- Output: 50,000 tokens (comprehensive documentation)

**Relative Cost**:
```
Input:    6,000 × 1x   =   6,000 units
Thinking: 12,000 × 1.25x =  15,000 units
Output:   50,000 × 5x   = 250,000 units
────────────────────────────────────
Total:                    271,000 units
```

**Cost breakdown**:
- Input: 2% of total
- Thinking: 6% of total
- Output: 92% of total

**Key takeaway**: High max_tokens dramatically increases costs.

## Cost Optimization Strategies

### Strategy 1: Optimize max_tokens First

**Why**: Output tokens are 5x more expensive than input/thinking

**Action**:
```yaml
# Before optimization
agent_params:
  budget_tokens: 20000
  max_tokens: 64000          # Very high

# After optimization
agent_params:
  budget_tokens: 20000
  max_tokens: 16000          # Right-sized for actual needs
```

**Impact**: Potentially 75% cost reduction if agent was hitting 64k limit.

### Strategy 2: Right-Size Thinking Budget

**Why**: Thinking tokens add cost but may not always be needed at high levels

**Action**:
```yaml
# For simple task agent
agent_params:
  budget_tokens: 10000       # Reduced from 20000
  max_tokens: 8000           # Reduced from 16000
```

**When to do this**: Agents handling straightforward, repetitive tasks.

### Strategy 3: Use Appropriate Models

**Sonnet vs Opus trade-off**:

**Sonnet**:
- 4x cheaper than Opus
- Sufficient for most tasks
- Faster response times

**Opus**:
- Highest capability
- 4x more expensive
- Use only when truly needed

**Action**: Default to Sonnet, upgrade to Opus only for agents requiring highest capability.

### Strategy 4: Minimize Persona Size

**Why**: Large personas increase input tokens on EVERY call

**Action**:
- Keep personas focused and concise
- Remove redundant explanations
- Use hierarchical structure (not flat lists)
- Consider prompt_metadata for repeated values

**Example**:
```yaml
# Inefficient (repeats workspace path)
persona: |
  Read from //legacyapp/source/
  Write to //legacyapp/analysis/
  Save progress to //legacyapp/.scratch/
  
# Efficient (uses metadata)
prompt_metadata:
  workspace: "//legacyapp"
  
persona: |
  Read from $workspace/source/
  Write to $workspace/analysis/
```

### Strategy 5: Design for Concise Outputs

**Why**: Long outputs are expensive (5x multiplier)

**Action**:
- Request specific, focused deliverables
- Use file outputs instead of streaming long content
- Break large outputs into multiple smaller tasks

**Example**:
```yaml
# Expensive: Single long response
"Generate complete 50-page analysis in your response"

# Efficient: File-based with progress updates
"Analyze and save findings to workspace files. Provide brief 
summary of what was saved and where."
```

## Cost Comparison Scenarios

### Scenario 1: Simple vs Over-Configured Assistant

**Over-Configured**:
```yaml
model_id: "claude-opus-4"          # Expensive model
agent_params:
  type: "claude_reasoning"
  budget_tokens: 40000             # Excessive thinking
  max_tokens: 64000                # Excessive output
```

**Right-Sized**:
```yaml
model_id: "claude-sonnet-4-5"      # Appropriate model
agent_params:
  type: "claude_reasoning"
  budget_tokens: 15000             # Sufficient thinking
  max_tokens: 16000                # Sufficient output
```

**Cost Impact**: Right-sized config could be 8-10x cheaper per interaction.

### Scenario 2: Clone Delegation Impact

**Without Clones** (Main agent does everything):
- Large persona loaded every time
- High token usage per task
- Context window fills quickly
- Eventually hits limits, burns out

**With Clones** (Rupert's pattern):
- Main agent stays lean, delegates sizable work
- Clones: Smaller personas, focused tasks
- Fresh context for each clone
- Better cost efficiency overall

**Cost Pattern**:
- Main agent: Lower per-interaction cost (efficient)
- Clones: Small individual costs, many interactions
- Total: Often more cost-effective + more reliable

## Model Selection Cost Impact

### Claude Sonnet vs Claude Opus

**When Sonnet is sufficient** (most agents):
```yaml
model_id: "claude-sonnet-4-5"
# Cost: 1x (baseline)
```

**When Opus is worth it**:
```yaml
model_id: "claude-opus-4"
# Cost: 4x more expensive
```

**Opus justified for**:
- Extremely complex orchestration
- Highest-stakes analysis where errors are costly
- Tasks requiring maximum reasoning capability

**Sonnet appropriate for**:
- Standard specialists
- Most orchestrators
- Assistants
- Validators
- 95% of agent use cases

## Monitoring and Optimization Workflow

### Step 1: Monitor Usage Patterns

Track over time:
- Average thinking tokens used vs budget
- Average output tokens used vs max
- Frequency of hitting limits

### Step 2: Identify Optimization Opportunities

**Signs of over-configuration**:
- Agent rarely uses more than 50% of budget_tokens
- Agent rarely uses more than 50% of max_tokens
- Using Opus when Sonnet would suffice

**Signs of under-configuration**:
- Agent frequently hits thinking budget limit
- Agent responses cut off at max_tokens
- Agent performance suffers

### Step 3: Adjust Configuration

**If over-configured**:
```yaml
# Reduce by 25-50%
budget_tokens: 20000 → 15000
max_tokens: 16000 → 12000
```

**If under-configured**:
```yaml
# Increase by 25-50%
budget_tokens: 20000 → 30000
max_tokens: 16000 → 24000
```

### Step 4: Test and Validate

- Test with representative tasks
- Verify agent still performs well
- Confirm cost reduction achieved
- Repeat optimization cycle

## Best Practices for Cost Management

### 1. Start Conservative, Adjust Up

Begin with standard configs, increase only if needed:
```yaml
# Starting point
agent_params:
  budget_tokens: 20000
  max_tokens: 16000
```

### 2. Match Config to Agent Type

Don't give every agent max resources:
- **Simple assistants**: 10000 / 8000
- **Standard agents**: 20000 / 16000
- **Complex orchestrators**: 30000 / 16000
- **Doc generators**: 20000 / 32000+

### 3. Favor File Operations Over Long Responses

```yaml
# Expensive
"Generate 10,000-word report in your response"

# Cost-effective
"Generate report and save to workspace. Provide brief summary."
```

### 4. Use Clone Delegation Strategically

- Main agent stays efficient
- Clones handle focused, time-bounded work
- Fresh context prevents burnout
- Often more cost-effective overall

### 5. Choose Sonnet Unless Opus Required

Default to Sonnet (4x cheaper), upgrade to Opus only when necessary.

## Cost vs Capability Trade-offs

### The Balance

**Lower costs** ⟷ **Higher capability**

Finding the right balance:
1. **Start with defaults** (middle ground)
2. **Monitor performance** (is agent constrained?)
3. **Adjust if needed** (increase only if necessary)
4. **Optimize over time** (reduce if over-provisioned)

### When to Prioritize Capability Over Cost

- High-stakes analysis where errors are expensive
- Complex orchestration critical to workflow
- Quality is paramount

### When to Prioritize Cost Over Capability

- High-volume, repetitive tasks
- Simple, straightforward operations
- Cost-sensitive environments

## Related Items

- **SETP-016: budget_tokens vs max_tokens** - Understanding the parameters
- **SETP-018: Common Configurations** - Recommended config patterns
- **SETP-003: YAML File Anatomy** - Where to set these parameters
- **SETP-015: Agent Type Patterns** - Typical configs by agent type
