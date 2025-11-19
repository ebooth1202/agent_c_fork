# FUND-003: What Are Unit Tests?

**Category**: Concepts & Fundamentals  
**ID**: FUND-003

## Overview

Unit tests are code that verifies one unit works correctly using the Arrange-Act-Assert pattern.

## Content

**Unit test** = Code that verifies one unit works correctly.

### The Pattern

```
Arrange → Act → Assert
  ↓       ↓      ↓
Setup  → Run  → Check if correct
```

### Real Example Test

```csharp
[Fact]
public void CalculateBasePremium_YoungDriver_Returns15Percent()
{
    // ARRANGE - Set up test
    var calculator = new PremiumCalculator();
    int age = 22;
    decimal vehicleValue = 20000m;
    decimal expected = 3000m;  // 20000 * 0.15
    
    // ACT - Run the unit
    decimal actual = calculator.CalculateBasePremium(age, vehicleValue);
    
    // ASSERT - Check if correct
    Assert.Equal(expected, actual);
}
```

**If the method returns wrong value:** Test fails → You know there's a bug

### Multiple Tests for One Unit

```csharp
// Test different scenarios for the SAME unit:

Test 1: Young driver (age 22) → Should return 15%
Test 2: Senior driver (age 70) → Should return 12%
Test 3: Regular driver (age 35) → Should return 10%
Test 4: Invalid age (age 15) → Should throw error
Test 5: Edge case (age 25) → Should return 10%
```

Each test = one scenario for that unit.

## Related Concepts

- **FUND-002: What Is a Unit?** - Understanding what is being tested
- **FUND-004: Why Unit Tests Matter** - The importance of testing
- **FUND-006: Real Example from SAMPLE Codebase** - Practical test example
