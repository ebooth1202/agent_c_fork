# FUND-001: Understanding Code Structure - Units, Classes, and Modules

**Category**: Concepts & Fundamentals  
**ID**: FUND-001

## Overview

Understanding the hierarchical organization of code from the smallest testable piece (units) through classes and modules to the full application.

## Content

### What is a Unit?
A **unit** is the smallest testable piece of code - typically a single method or function.

```csharp
// This single method is a "unit"
public decimal CalculatePremium(int age, decimal value)
{
    if (age < 25) return value * 0.15m;
    return value * 0.10m;
}
```

### What is a Class?
A **class** is a collection of related methods and data that work together.

```csharp
// A class contains multiple units (methods)
public class PremiumCalculator
{
    public decimal CalculateBasePremium() { }  // Unit 1
    public decimal ApplyDiscounts() { }        // Unit 2
    public bool ValidateInput() { }            // Unit 3
}
```

### What is a Module?
A **module** is a larger component containing multiple related classes.

```
Module: APP.Core.Configuration (entire folder/project)
├── Class: AppSettings
│   ├── Method: GetConnectionString()
│   └── Method: ValidateSettings()
├── Class: ConfigLoader
│   └── Method: LoadConfig()
└── Class: ConfigValidator
    └── Method: Validate()
```

### The Hierarchy

```
Application
└── Module (large component)
    └── Class (related methods)
        └── Unit (single method) ← Smallest testable piece
```

**Example:**
- **Application**: BusinessApp System
- **Module**: APP.Core.Validation (validation logic)
- **Class**: EmailValidator (email validation)
- **Unit**: `ValidateEmailFormat()` method

## Related Concepts

- **FUND-002: What Is a Unit?** - Detailed exploration of units
- **FUND-003: What Are Unit Tests?** - How to test units
