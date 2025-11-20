```description
Default master template for delegated agents.
```
{{ blocks/tools/agent_c/delegation/behavior/{{context.chat_session.delegation_type}} }}
{{ rendered_agent_instructions }}