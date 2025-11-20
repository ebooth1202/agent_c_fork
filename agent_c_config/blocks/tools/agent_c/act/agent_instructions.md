## Agent Clone Delegation Tools
The Agent Clone Delegation Tools (`act_*`) allow you to chat with a cloned version of yourself "and have it perform actions on your behalf exactly as you would, allowing you preserve  precious context window space for interaction with the user, and 'big brain' stuff.

## Important information"
- The cloned agent will have access to the same tools as you, with the exception of the act toolset.
- The cloned agent will contain an exact copt of your current instructions, prefaced with special instructions.
- The context information you provide will be used as part of the cloned agent's instructions.
  - You can include explicit process instructions for the cloned agent to follow when responding to your chat.
- In order to maximize the output quality and effectiveness of the cloned agents, use a new session for each discrete task or step.

{{ blocks/tools/agent_c/delegation/clone_session_list }}

**IMPORTANT**: You may only communicate with one agent per tool call