# CAP Document Structure Comparison Guide
## November 8, 2025

---

## 📊 Two Alternative Structures for Client Review

You now have **TWO versions** of the CAP Policy Level Coverages document with different structural approaches for handling complex multi-level progressive disclosure.

---

## 📁 File Locations

### **Option 1: Standard Hierarchical Numbering**
**File**: `//IFI/reverse_engineering/CAP_Policy_Level_Coverages_STANDARD_FORMAT.md`

**Structure**: Traditional nested subsection numbering
```
2.4 Hired/Borrowed/Non-Owned
    2.41 Field Specifications
    2.42 Progressive Disclosure - Level 1
    2.43 Progressive Disclosure - Level 2A: Non-Ownership Liability
        2.436 Symbol Auto-Assignment Effect
    2.44 Progressive Disclosure - Level 2B: Hired/Borrowed Liability
        2.446 Symbol Auto-Assignment Effect
    2.45 Progressive Disclosure - Level 3: Hired Car Physical Damage
        2.456 Symbol Auto-Assignment Effects
    2.457 Complete Option Sets
    2.458 Data Storage
    2.459 UI Alert Messages
    2.4510 Informational Guidance
    2.4511 Source Code Details
```

**Issue**: Numbering goes beyond X.XX format (2.436, 2.4511)

---

### **Option 2: Repeated Section Number with Descriptive Suffixes**
**File**: `//project/ifi/reverse_engineering/CAP_Policy_Level_Coverages_2.4_up.md`

**Structure**: Multiple sections all numbered "2.4" with descriptive suffixes
```
2.4 Hired/Borrowed/Non-Owned (Overview with structural note)
    2.41 Field Specifications
    2.42 Progressive Disclosure Overview
    2.43 Complete Option Sets
    2.44 Data Storage
    2.45 UI Alert Messages
    2.46 Informational Guidance
    2.47 Source Code Details

2.4 Hired/Borrowed/Non-Owned - Level 2A: Non-Ownership Liability
    2.41 Field Specifications
    2.42 Progressive Disclosure Fields
    2.43 Symbol Auto-Assignment Effect (Symbol 9)
    2.44 User Selections/User Interactions
    2.45 Data Storage
    2.46 UI Alert Messages
    2.47 Source Code Details

2.4 Hired/Borrowed/Non-Owned - Level 2B: Hired/Borrowed Liability
    2.41 Field Specifications
    2.42 Progressive Disclosure Field
    2.43 Symbol Auto-Assignment Effect (Symbol 8)
    2.44 User Selections/User Interactions
    2.45 Data Storage
    2.46 UI Alert Messages
    2.47 Source Code Details

2.4 Hired/Borrowed/Non-Owned - Level 3: Hired Car Physical Damage
    2.41 Field Specifications
    2.42 Progressive Disclosure Fields
    2.43 Symbol Auto-Assignment Effects (Comp & Coll Symbol 8)
    2.44 Complete Option Sets
    2.45 User Selections/User Interactions
    2.46 Data Storage
    2.47 UI Alert Messages
    2.48 Source Code Details

2.5 Farm Pollution Liability
```

**Benefit**: Stays within X.XX format, clearly groups related sections

---

## 📊 Side-by-Side Comparison

| Aspect | Option 1 (Standard) | Option 2 (Repeated 2.4) |
|--------|---------------------|------------------------|
| **Numbering Depth** | Goes to 2.4511 | Stays at 2.XX max |
| **Section Count** | 1 large section | 4 parallel sections |
| **Logical Grouping** | Nested hierarchy | Repeated number grouping |
| **Uniqueness** | Each subsection unique number | Multiple "2.4" sections |
| **Table of Contents** | Single 2.4 entry | Four 2.4 entries |
| **Cross-References** | "See 2.436" | "See 2.4 Level 2A" |
| **Business Logic** | Shows parent-child nesting | Shows same coverage different aspects |
| **Findability** | All under one section | Search returns multiple 2.4s |
| **Convention** | Standard markdown | Unconventional but logical |

---

## 💭 Pros and Cons

### Option 1: Standard Hierarchical (Original)

**PROS**:
- ✅ Standard markdown numbering convention
- ✅ All content in single section (easy to find)
- ✅ Unique subsection numbers for cross-reference
- ✅ Clear parent-child visual hierarchy

**CONS**:
- ❌ Exceeds X.XX format (goes to 2.4511)
- ❌ Deep nesting may be harder to scan
- ❌ Symbol subsections buried deep (2.436, 2.446, 2.456)

---

### Option 2: Repeated 2.4 with Suffixes (New)

**PROS**:
- ✅ Stays within X.XX format limit (2.41-2.48 max)
- ✅ Repeated "2.4" clearly shows "same coverage"
- ✅ Each level documented as complete standalone section
- ✅ Symbol effects more prominent (2.43 level)
- ✅ Easier to scan individual levels
- ✅ Fresh subsection numbering per level (cleaner)

**CONS**:
- ❌ Unconventional (multiple sections same number)
- ❌ Table of contents shows four "2.4" entries
- ❌ Cross-reference must use descriptive text
- ❌ Search for "2.4" returns multiple sections
- ❌ Automated tools might flag duplicate numbers

---

## 🎯 Use Case Recommendations

### **Choose Option 1 (Standard) If**:
- Client prefers traditional documentation conventions
- Automated tools will parse the document
- Cross-references need to be numeric only ("See 2.436")
- Single consolidated section preferred

### **Choose Option 2 (Repeated 2.4) If**:
- Client wants to stay within X.XX format strictly
- Logical grouping more important than unique numbers
- Each level deserves standalone section treatment
- Symbol effects should be more prominent
- Descriptive cross-references acceptable ("See 2.4 Level 2A")

---

## 📋 Client Decision Points

### Questions to Ask Client:

1. **Format Preference**: Do you require strict X.XX maximum numbering depth?
2. **Uniqueness**: Do section numbers need to be globally unique?
3. **Cross-References**: Are descriptive cross-references acceptable ("See 2.4 Level 2A") vs numeric ("See 2.436")?
4. **Table of Contents**: Are multiple sections with same number acceptable?
5. **Tooling**: Will automated tools parse this document?

---

## 💡 Recommendation for Presentation

**Show client BOTH files** and explain:

**Option 1** (Standard):
> "Traditional hierarchical structure - all under one 2.4 section. Numbering goes deeper (2.4511) to accommodate all subsections. This is standard markdown convention."

**Option 2** (Repeated 2.4):
> "Multiple 2.4 sections with descriptive suffixes - stays within 2.XX format limit. All 'Level 2.4' sections represent components of the same policy-level coverage. More prominent symbol effect documentation."

**Ask**:
> "Which structure do you prefer for documenting complex multi-level progressive disclosure coverages?"

---

## 🔄 Easy Conversion

**If client chooses Option 2**, we can:
- ✅ Apply same structure to other complex coverages (if any exist in other LOBs)
- ✅ Use as template for future complex hierarchies
- ✅ Update documentation standard to allow repeated numbers for hierarchies

**If client chooses Option 1**, we can:
- ✅ Keep traditional structure
- ✅ Note that deep numbering is acceptable for complex coverages
- ✅ Possibly update format standard to allow X.XXX for progressive disclosure

---

## ✅ Both Files Ready

**Both documents are complete, accurate, and client-ready** - just different structural approaches for the same content.

**Client can choose based on their preference for**:
- Format strictness (X.XX max)
- Numbering uniqueness
- Documentation tools compatibility
- Visual organization preference

---

**Recommendation**: Present both, let client decide which structure they prefer for complex progressive disclosure coverages.

---

**Created By**: Rita the Requirements Reverse Engineer  
**Date**: November 8, 2025  
**Purpose**: Structure comparison for client decision  
**Status**: ✅ Both options ready for review
