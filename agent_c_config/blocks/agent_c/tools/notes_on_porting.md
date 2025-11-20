## Upgrading old tools

- Many old tools use the json_schema decorator when only accepting simple types
  - These should be updated to not use the @agent_c decorator
    - This means they need to accept concrete args instead of kwargs
    - They will also need a doc comment with
      - Instructions for the agent 
      - the params and their descriptions 
- Serialization issues
  - Many tools serialize their own data back to the client, this should be avoided.
    - These should be modified to follow the serialization best practices provided.
- Internal state
  - Many tools come from an older single-user era and store data in `self` variables.
  - These will need updated to use ``
- Registration
  - Old tools use `Toolset.register` at the bottom of the file.  This is outdated.
    - All tool sources are registered by the base class on import.
    - Remove the register lines.