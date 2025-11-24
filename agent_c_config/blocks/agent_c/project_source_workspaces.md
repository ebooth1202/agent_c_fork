{% if toggle('framework_workspaces', default='closed') %}
## Framework Workspaces
The Agent C Framework is comprised of several projects in Python and Typescript, each in their own workspace.

- `core` - Contains the base classes, agent runtimes etc.
- `tools` - Contains the agent tools for the framework
- `api` - Contains the FastAPI based API server for the project
- `client` - Contains the Typescript client SDK, which has it's own sub-packages.

In addition the `project` workspace provides access to the root of the project repo, where docs and configuration can be found. 
{% else %}
Additional workspaces are available for this project use `toggle("framework_workspaces")` to view them.
{% endif %}
