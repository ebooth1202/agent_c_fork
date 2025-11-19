# FUND-004: Why Unit Tests Matter

**Category**: Concepts & Fundamentals  
**ID**: FUND-004

## Overview

Four key reasons why unit tests are essential for software development: catching bugs, documenting behavior, enabling safe changes, and building confidence.

## Content

### 1. Catch Bugs Immediately
```
Write: return value * 1.5m  (Wrong! 150% instead of 15%)
Test:  Expected 3000, got 30000 ❌
Fix:   return value * 0.15m  (Correct!)
Test:  Expected 3000, got 3000 ✅
```

### 2. Document How Code Should Work
```csharp
// Test names explain behavior:
CalculateBasePremium_YoungDriver_Returns15Percent()
CalculateBasePremium_InvalidAge_ThrowsException()

// Reading tests = Understanding code
```

### 3. Enable Safe Changes
```
Without tests: Change code → Cross fingers → Hope nothing broke
With tests:    Change code → Run tests → Know immediately if broken
```

### 4. Build Confidence
```
✅ 47 tests passing → "Code works correctly"
❌ 12 tests failing → "I broke something, need to fix"
```

## Related Concepts

- **FUND-003: What Are Unit Tests?** - Understanding what tests are
- **FUND-005: Test Types Comparison** - Different testing levels
