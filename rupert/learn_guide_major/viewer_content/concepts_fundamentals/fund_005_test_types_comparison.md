# FUND-005: Test Types Comparison

**Category**: Concepts & Fundamentals  
**ID**: FUND-005

## Overview

Comparison of three main test types: unit tests, integration tests, and system tests, showing their scope, speed, and dependencies.

## Content

| Type | Tests | Speed | Dependencies |
|------|-------|-------|--------------|
| **Unit** | One method in isolation | Fast (ms) | None |
| **Integration** | Multiple units together | Slower (sec) | Database, APIs |
| **System** | Entire application | Slowest (min) | Everything |

**Example:**
- **Unit Test**: "Does `CalculatePremium()` return correct value?"
- **Integration Test**: "Can system save policy AND send email?"
- **System Test**: "Full user workflow: login → create policy → payment"

## Related Concepts

- **FUND-003: What Are Unit Tests?** - Focus on unit testing level
- **FUND-007: Quick Mental Model (Car Analogy)** - Visual analogy of test types
