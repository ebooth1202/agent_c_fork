# FUND-002: What Is a Unit?

**Category**: Concepts & Fundamentals  
**ID**: FUND-002

## Overview

A unit is the smallest piece of code you can test independently - typically a single method or function.

## Content

A **unit** = the smallest piece of code you can test independently.

**Most commonly:** One method or function.

### Real Example from Application Code

```csharp
// File: PremiumCalculator.cs
public class PremiumCalculator
{
    // THIS METHOD is a "unit"
    public decimal CalculateBasePremium(int driverAge, decimal vehicleValue)
    {
        if (driverAge < 16)
            throw new ArgumentException("Driver too young");
        
        if (driverAge < 25)
            return vehicleValue * 0.15m;  // Young driver: 15%
        
        if (driverAge > 65)
            return vehicleValue * 0.12m;  // Senior: 12%
        
        return vehicleValue * 0.10m;  // Regular: 10%
    }
}
```

**What makes it a unit:**
- Single responsibility: calculates base premium
- Clear inputs: age and vehicle value
- Clear output: premium amount
- Can be tested independently

## Related Concepts

- **FUND-001: Understanding Code Structure** - Units within class hierarchies
- **FUND-003: What Are Unit Tests?** - How to test units
