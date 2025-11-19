# FUND-007: Quick Mental Model (Car Analogy)

**Category**: Concepts & Fundamentals  
**ID**: FUND-007

## Overview

A car analogy that explains the difference between units, unit tests, integration tests, and system tests in an intuitive way.

## Content

Think of your application like a **car**:

- **Unit** = One part (brake pedal)
- **Unit Test** = Testing just the brake:
  - Press lightly → Slows down ✓
  - Press hard → Stops quickly ✓
  - Release → No braking ✓
  - Press when stopped → Stays stopped ✓

- **Integration Test** = Test brake + wheels + engine together
- **System Test** = Test drive the whole car

**You test the brake pedal separately to ensure IT works before testing the whole car.**

## Related Concepts

- **FUND-002: What Is a Unit?** - Understanding the "brake pedal" in code
- **FUND-003: What Are Unit Tests?** - Testing the "brake pedal"
- **FUND-005: Test Types Comparison** - Formal comparison of test levels
