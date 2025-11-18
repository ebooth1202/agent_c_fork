## The InteractionContext

The `InteractionContext` acts as a source of information for tools and runtimes, as well as providing data / helper methods to the prompt rendering system. It is supplied as an agruement to any tool which declares a `context` parameter.  Note:  This will NOT be included in the JSON schema sent to the agent.  

Of interest to tools are the following:

```python
# From: `//core/src/agent_c/agent_runtimes/models/interaction_context.py`
interaction_id: str            # The ID of the interaction, used to identify the interaction in the system.
chat_session: 'ChatSession'    # The chat session that this interaction is part of.
chat_user: 'ChatUser'          # The user associated with the interaction.
client_wants_cancel: threading.Event  # An event that is set when the client wants to cancel the interaction. this is used to signal the agent / tools to stop processing.
notifier: 'UserNotifier'       # An object that allows tools to send information to the user  
tool_cache: 'ToolCache'        # A server wide disk cache for tools to use
current_agent: 'CurrentAgentConfiguration' # The latest model derived from `AgentConfigurationBase` 
machines: 'StateMachineOrchestrator' # Provides access to state machine instances that are active in the chat session.
event_opts: Dict[str, Any]  # Provides the options needed to populate the session bits of SessionEventModels
prompt_builder: PromptBuilder # Provides access to the prompt rendering system to render templates
tool_collection: ToolCollection # Provides access to the active tool/tool source instances for the current agent.

# Have the UI display formatted Markdown text.  See: `//core/docs/markdown_examples.md`
async def render_media_markdown(self, markdown_text: str, sent_by_class: Optional[str] = None,sent_by_function: Optional[str] = None, file_name: Optional[str] = None, foreign_content: bool = False)

# Have the UI display media like images.    
async def render_media(self,  content_type: str, name: Optional[str] = None, url: Optional[str] = None, content: Optional[str] = None, content_bytes: Optional[bytes] = None,sent_by_class: Optional[str] = None, sent_by_function: Optional[str] = None, file_name: Optional[str] = None, foreign_content: bool = False)

# have the UI display an error toast from a tool    
def send_tool_error(self, tool_name: str, error: str, role: Optional[str] = None):

# have the UI display a warning toast from a tool    
async def send_tool_warning(self, tool_name: str, error: str, role: Optional[str] = None)

# Have the UI display a system message in the chat list, with 'info', 'warning' and 'error' severities
# The content will be rendered as Markdown.  See: `//core/docs/markdown_examples.md` for special markdown features. 
async def send_system_message(self, content: str, severity: str = "info", role: Optional[str] = None):
    
async def send_event(self, event: BaseEvent)
```
