import os

initial_tool_imports = os.environ.get("AGENT_C_INITIAL_TOOL_IMPORTS", "agent_c_tools.tools.full").split(",")

for tool_module in initial_tool_imports:
    tool_module = tool_module.strip()
    if tool_module:
        __import__(tool_module)


tools_discovered = len(initial_tool_imports) > 0