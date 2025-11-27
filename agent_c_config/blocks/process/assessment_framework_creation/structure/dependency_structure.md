## Dependency Structure Schema

This defines how dependencies are represented in the YAML framework output. Dependencies capture relationships between categories and subcategories that affect implementation order and maturity progression.

### Dependency Types

**Depends On**: Prerequisites that must be in place for effective implementation
- Example: "Risk Identification" depends on "Risk Taxonomy" being established

**Impacted By**: External factors that influence effectiveness or outcomes  
- Example: "AI Model Documentation" is impacted by "Data Governance" maturity

### YAML Schema

```yaml
# Dependencies at the framework level
dependencies:
  cross_cutting:
    - description: "Description of cross-cutting dependency affecting multiple categories"
      affects:
        - category_id: "CATEGORY-1"
        - category_id: "CATEGORY-2"
      rationale: "Why this is a cross-cutting concern"

# Dependencies at the category level
categories:
  - id: "CATEGORY-ID"
    title: "Category Title"
    
    dependencies:
      depends_on:
        - category_id: "OTHER-CATEGORY-ID"
          category_title: "Other Category Title"
          rationale: "Explanation of why this category depends on the other"
      
      impacted_by:
        - category_id: "OTHER-CATEGORY-ID"
          category_title: "Other Category Title"
          rationale: "Explanation of how the other category impacts this one"
    
    # Dependencies at the subcategory level
    subcategories:
      - id: "SUBCAT-ID"
        title: "Subcategory Title"
        
        dependencies:
          depends_on:
            - subcategory_id: "OTHER-SUBCAT-ID"
              subcategory_title: "Other Subcategory Title"
              category_id: "PARENT-CATEGORY-ID"
              rationale: "Explanation of dependency"
          
          impacted_by:
            - subcategory_id: "OTHER-SUBCAT-ID"
              subcategory_title: "Other Subcategory Title"
              category_id: "PARENT-CATEGORY-ID"
              rationale: "Explanation of impact"
```

### Dependency Guidelines

**Logical Dependencies**:
- Foundational requirements (policies before processes)
- Prerequisite capabilities (identification before assessment)
- Sequential dependencies (design before implementation)
- Integration points (governance affects all technical areas)

**Direct vs. Cross-Cutting**:
- **Direct Dependencies**: Specific category/subcategory relationships
- **Cross-Cutting Dependencies**: Themes that affect multiple areas (e.g., "Data Quality," "Executive Sponsorship")

**Rationale Requirements**:
- Explain WHY the dependency exists
- Be specific about the nature of the relationship
- Avoid generic statements like "needed for success"
- Focus on concrete impacts or prerequisites

### Validation Criteria

When creating or validating dependencies:

- [ ] Dependencies are logical and justified
- [ ] Rationales clearly explain the relationship
- [ ] All referenced IDs are valid and exist in the framework
- [ ] Both depends_on and impacted_by are considered
- [ ] Direct dependencies are separated from cross-cutting
- [ ] No circular dependencies exist
- [ ] Dependencies align with maturity progression logic

### Example Dependency Entries

**Good Category Dependency:**
```yaml
depends_on:
  - category_id: "GOVERN-1"
    category_title: "Policies, Processes, and Procedures"
    rationale: "Risk assessment processes require established governance policies and procedures to define scope, authority, and escalation paths for risk management activities"
```

**Poor Category Dependency:**
```yaml
depends_on:
  - category_id: "GOVERN-1"
    rationale: "Needed for governance"  # Too vague
```

**Good Subcategory Dependency:**
```yaml
depends_on:
  - subcategory_id: "MAP-1.1"
    subcategory_title: "Risk Taxonomy"
    category_id: "MAP-1"
    rationale: "Effective risk identification requires an established taxonomy to categorize and classify risks consistently across the organization"
```

**Good Cross-Cutting Dependency:**
```yaml
cross_cutting:
  - description: "Data Quality and Availability"
    affects:
      - category_id: "MAP-5"  # Data Quality
      - category_id: "MEASURE-2"  # Performance Metrics
      - category_id: "MANAGE-3"  # Risk Mitigation
    rationale: "Data quality directly impacts the effectiveness of mapping AI capabilities, measuring AI performance, and managing AI risks. Poor data quality cascades across all measurement and management activities"
```
