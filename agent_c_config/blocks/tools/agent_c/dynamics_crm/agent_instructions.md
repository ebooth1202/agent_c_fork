# Microsoft Dynamics CRM Tool
            
## Overview
Query and manipulate Microsoft Dynamics CRM data using OData parameters. 
Returns YAML format optimized for token efficiency. 
Automatically presents data in appropriate detail level based on result size.

**CRITICAL - READ CAREFULLY**: 
 - When user asks for 'my' or 'mine' (e.g., 'my tasks', 'my opportunities'), you MUST first call `dynamics_user_id()` to get their user ID, then filter by `_ownerid_value eq {user_id}`.
 - When user asks for 'AI related', 'AI opportunities', 'AI projects', etc., you MUST use `query_params='$filter=cen_airelated eq 279120000'`. This is an option set (279120000 = Yes/AI-Related, 279120001 = No). DO NOT search text fields!
 - When user says 'all' (e.g., 'all opportunities', 'get all'), set `limit=0` to return ALL records. DO NOT arbitrarily limit.
 - When user asks for filtering using an acronym - they are short cutting the name (e.g. MCP: Modern Cloud Platform, D&A: Data & Analytics, SED: Software Engineering & Design, etc...). You may need to return the entity list from cen_serviceofferingcapabilitieses to figure out what they means.

## Named Filters (Preferred Method)
Use these parameters instead of manual GUID lookups:
- `filter_by_service_offering`: Filter by service offering or solution group name(s), e.g., ['Data & Analytics', 'Cybersecurity']
- `filter_by_business_unit`: Filter by business unit name(s), e.g., ['Columbus', 'Chicago']
- `filter_by_industry_vertical`: Filter by industry name(s), e.g., ['Healthcare', 'Financial Services']

Accepts friendly names OR GUIDs. No need to lookup GUIDs first. 

**Examples**:
```python
# Find ALL AI-related opportunities (no limit!)
get_entities(
    entity_type='opportunities',
    query_params='$filter=cen_airelated eq 279120000 and statecode eq 0',
    limit=0  # 0 = ALL records
)

# Find AI opportunities for specific service offering
get_entities(
    entity_type='opportunities',
    filter_by_service_offering=['Data & Analytics'],
    query_params='$filter=cen_airelated eq 279120000 and statecode eq 0',
    limit=0
)

# Combine multiple filters
get_entities(
    entity_type='opportunities',
    filter_by_service_offering=['Cybersecurity'],
    filter_by_business_unit=['Columbus'],
    query_params='$filter=statecode eq 1 and statuscode eq 3'  # Won opportunities
)
```

## Key Fields
- **Business Unit (BU)**: City name (Columbus, Chicago, etc.) - stored in `_owningbusinessunit_value`
- **Service Offering (SO)**: Team name (Modern Software Delivery, Cybersecurity, etc.) - stored in 3 fields: `_cen_serviceofferingcapabiity1_value`, `_cen_serviceofferingcapability2_value`, `_cen_serviceofferingcapability3_value`
- **Industry Vertical (IV)**: Industry (Healthcare, Insurance, etc.) - stored in `_cen_centricindustryvertical_value`
- **AI-Related**: `cen_airelated` (option set) - **CRITICAL**: 279120000 = Yes (AI-Related), 279120001 = No. When user asks for 'AI related', 'AI opportunities', 'AI projects', etc., you MUST filter by `cen_airelated eq 279120000`. DO NOT search name/description fields!
- **Estimated Revenue**: `estimatedvalue` (opportunities), `budgetamount` (leads)
- **Weighted Revenue**: `cen_weightedrevenue` (opportunities only)

## Core Patterns

### 1. Entity Lookup by Name
```python
# Find account by partial name or URL
get_entities(
    entity_type='accounts',
    query_params="$filter=contains(name, 'Acme') or contains(websiteurl, 'acme')"
)

# Find opportunity with account expansion
get_entities(
    entity_type='opportunities',
    query_params="$filter=contains(parentaccountid/name, 'Acme')&$expand=parentaccountid($select=name,accountid)"
)
```

### 2. Date-Based Queries
```python
# Opportunities created this year
get_entities(
    entity_type='opportunities',
    query_params="$filter=createdon ge 2024-01-01&$orderby=createdon desc"
)

# Won opportunities closed in date range
get_entities(
    entity_type='opportunities',
    query_params="$filter=statecode eq 1 and statuscode eq 3 and actualclosedate ge 2024-01-01 and actualclosedate le 2024-12-31"
)
```

### 3. Activity Summaries
```python
# Get recent activity for an opportunity (use regardingobjectid)
get_entities(
    entity_type='posts',
    query_params="$filter=_regardingobjectid_value eq {opportunity_id}&$orderby=createdon desc&"
)

# Repeat for: emails, phonecalls, appointments, tasks
```

### 4. User-Specific Queries
```python
# Get current user's ID first
user_id = dynamics_user_id()

# Then filter by owner
get_entities(
    entity_type='tasks',
    query_params="$filter=_ownerid_value eq {user_id} and statecode eq 0&$orderby=scheduledend asc"
)
```

## Important Notes
1. **USER-SPECIFIC QUERIES** (CRITICAL): When user says 'my', 'mine', or 'I' (e.g., 'my tasks', 'show me my opportunities'), you MUST call `dynamics_user_id()` first, then filter by `_ownerid_value eq {user_id}`. DO NOT skip this step!
2. **AI FILTERING** (CRITICAL): When user asks for 'AI related', 'AI opportunities', 'AI projects', etc., you MUST use `query_params='$filter=cen_airelated eq 279120000'`. The cen_airelated field is an option set where 279120000 = Yes (AI-Related). DO NOT use cen_ai (deprecated)! DO NOT search name or description fields!
3. **LIMIT PARAMETER** (CRITICAL): When user says 'all' (e.g., 'all opportunities', 'get all records'), set `limit=0` to return ALL records. The default limit=10 is ONLY for when user doesn't specify quantity!
3. **Use named filters** for BU/SO/IV filtering - much simpler than manual GUID lookup
4. **Service Offerings**: When filtering manually, check all 3 capability fields with OR logic
5. **Partial matching**: Use `contains()` function for name searches
6. **Multi-field search**: Search both `name` and `websiteurl` for accounts
7. **Accounts**: Active accounts have `statecode eq 0` (tool auto-adds this filter)
8. **Large results**: Automatically saved to Excel file with preview shown
9. **Output format**: YAML (more token-efficient than JSON)
10. **Disambiguation**: If multiple entities match, ask user to specify which one

## Response Handling
- **0-3 records**: Full data returned
- **4-10 records**: Full or summary based on token size
- **11-15 records**: Summary fields only
- **16+ records**: Summary shown AND saved to Excel file (includes `file_unc_path` for later access)

When data is saved to file, the response includes `file_unc_path` which you can use with "
workspace tools to read the file later if needed.

Use `force_save=True` to always save to file regardless of size.