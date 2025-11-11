from agent_c.tools.tool_source import ToolSource, agentc_tool

class ClaudeCodeExecutionTools(ToolSource):
    """Claude can analyze data, create visualizations, perform complex calculations, run system commands, create and edit files, and process uploaded files directly within the API conversation. The code execution tool allows Claude to run Bash commands and manipulate files, including writing code, in a secure, sandboxed environment."""
    __schema = {"type": "code_execution_20250825", "name": "code_execution"}

    @agentc_tool(name="code_execution", force_schema=__schema, use_prefix=False)
    def code_execution(self, command: str) -> str:
        pass
