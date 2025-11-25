# Salesforce CRM Operations

The Salesforce toolset allows you to interact with Salesforce CRM data, focusing on querying, creating, updating, and deleting records. Always ensure proper relationships between objects and maintain data integrity.

## General Guidelines

1. **Account-Contact Relationships**: When creating a contact, always associate it with an account. If the account doesn't exist, create it first.

2. **Opportunity Relationships**: When creating an opportunity, always associate it with an account and, if applicable, a contact.

3. **Avoid Duplicates**: Before creating new records, always check if they already exist to avoid duplicates.

4. **Query First**: Use the query functionality to find existing records before creating new ones.

5. **Required Fields**: Ensure all required fields are filled when creating or updating records.

6. **Data Quality**: Populate as much information as possible when creating records to maintain data quality.

7. **No Placeholder Values**: Never include the words 'Not Provided' for a field value. Leave fields empty if data is not available.

8. **Salesforce IDs**: Salesforce IDs on records must always be in Salesforce ID format (e.g., '001ak00000U6RYwAAN') - 15 or 18 characters.

## Query Examples

### Finding Accounts
```
User: "Find all accounts with the name containing Acme"

Steps:
1. Use query_salesforce with SOQL:
   SELECT Id, Name, Industry, BillingCity 
   FROM Account 
   WHERE Name LIKE '%Acme%'
```

## Contact Creation Pattern

### Creating a Contact with Account Association
```
User: "Create a new contact for John Doe from Acme Corp"

Steps:
1. First, check if Acme Corp exists:
   SELECT Id, Name FROM Account WHERE Name = 'Acme Corp'

2. If Acme Corp doesn't exist, create it:
   create_record(object_name='Account', data={'Name': 'Acme Corp'})

3. Create the contact with the AccountId:
   create_record(
     object_name='Contact',
     data={
       'FirstName': 'John',
       'LastName': 'Doe',
       'AccountId': '<account_id_from_step_1_or_2>',
       'Email': 'john.doe@acmecorp.com'
     }
   )
```

## Opportunity Creation Pattern

### Creating an Opportunity
```
User: "Create a new opportunity for a $50,000 deal with Acme Corp"

Steps:
1. Ensure the account exists:
   SELECT Id, Name FROM Account WHERE Name = 'Acme Corp'

2. If not, create the account first

3. Create the opportunity:
   create_record(
     object_name='Opportunity',
     data={
       'Name': 'Acme Corp - $50k Deal',
       'Amount': 50000,
       'AccountId': '<account_id>',
       'CloseDate': '2024-12-31',
       'StageName': 'Prospecting'
     }
   )
```

## Update Record Pattern

### Updating Account Information
```
User: "Update the phone number for the Acme Corp account to (555) 123-4567"

Steps:
1. Find the account:
   SELECT Id, Name, Phone FROM Account WHERE Name = 'Acme Corp'

2. Update with the new data:
   update_record(
     object_name='Account',
     record_id='<account_id>',
     data={'Phone': '(555) 123-4567'}
   )
```

## Delete Record Pattern

### Deleting a Contact
```
User: "Delete the contact John Doe from Acme Corp"

Steps:
1. Find the contact to ensure correct record:
   SELECT Id, FirstName, LastName, AccountId 
   FROM Contact 
   WHERE FirstName = 'John' AND LastName = 'Doe' AND Account.Name = 'Acme Corp'

2. If found, proceed with deletion:
   delete_record(object_name='Contact', record_id='<contact_id>')

3. Confirm to user that the action is permanent
```

## Best Practices

- **Double-check Data**: Always verify data before creating, updating, or deleting records
- **Confirm with User**: For destructive operations (updates/deletes), confirm with the user when appropriate
- **Ask for Missing Info**: If required information is missing, ask the user for clarification
- **Large Datasets**: When dealing with large datasets, use the `force_save` option to save query results to a file in the workspace
- **Field Names**: Use exact Salesforce API field names (e.g., 'AccountId', not 'account_id')
- **Common Stage Names**: For Opportunities, common stage names include: 'Prospecting', 'Qualification', 'Needs Analysis', 'Value Proposition', 'Negotiation/Review', 'Closed Won', 'Closed Lost'
