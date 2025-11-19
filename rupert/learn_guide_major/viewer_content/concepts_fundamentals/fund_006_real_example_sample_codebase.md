# FUND-006: Real Example from SAMPLE Codebase

**Category**: Concepts & Fundamentals  
**ID**: FUND-006

## Overview

A complete working test example from VrTests/EmailValidatorTests.cs showing three test scenarios for email validation.

## Content

```csharp
// File: VrTests/EmailValidatorTests.cs
[TestClass]
public class EmailValidatorTests
{
    [TestMethod]
    public void EmailListTests()
    {
        var emailList = new List<QuickQuoteEmail>();
        emailList.Add(new QuickQuoteEmail());
        
        // TEST 1: Empty email should fail
        emailList[0].Address = "";
        var result = EmailValidator.ValidateEmailList(emailList);
        Assert.IsTrue(result.HasError("EmailEmpty"));
        
        // TEST 2: Invalid format should fail
        emailList[0].Address = "5367367";
        result = EmailValidator.ValidateEmailList(emailList);
        Assert.IsTrue(result.HasError("EmailInvalid"));
        
        // TEST 3: Valid email should pass
        emailList[0].Address = "user@site.com";
        result = EmailValidator.ValidateEmailList(emailList);
        Assert.IsFalse(result.HasError("EmailInvalid"));
    }
}
```

**What's being tested:**
- **The Unit**: `EmailValidator.ValidateEmailList()` method
- **Three scenarios**: empty, invalid format, valid format
- **Assertions**: Check if correct validation errors appear

## Related Concepts

- **FUND-002: What Is a Unit?** - EmailValidator is the unit being tested
- **FUND-003: What Are Unit Tests?** - The test pattern demonstrated here
