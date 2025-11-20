## Agent C Framework workspaces

The Agent C framework is comprised of several sub projects in Python and Typecript, each in their own workspace.

- `core` - Contains the base classes, agent runtimes etc.
- `tools` - Contains the agent tools for the framework
- `api` - Contains the FastAPI based API server for the project
- `client` - Contains the Typescript client SDK, which has it's own sub-packages.

In addition the `project` workspace provides access to the root of the project repo, where docs and configuration can be found. 