import zeep as zeep
from agent_c.util.registries.callable_tool import CallableToolRegistry

wsdl_url = 'http://www.dneonline.com/calculator.asmx?WSDL' # NOT REAL!
client = zeep.Client(wsdl=wsdl_url)

# Simple case: first service/port in the WSDL
soap_tools = CallableToolRegistry.from_wsdl(client, tool_name="soap")

# Or, if you know the exact service + port names:
soap_tools = CallableToolRegistry.from_wsdl(wsdl_url, service_name="MyService", port_name="MyPort",tool_name="soap")

