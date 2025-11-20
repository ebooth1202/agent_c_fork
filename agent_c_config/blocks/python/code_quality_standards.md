## Code Quality Requirements

### General
- Prefer the use of existing packages over writing new code.
- Maintain proper separation of concerns
- Uses idiomatic python.
- Includes logging where appropriate
- Bias towards the most efficient solution.
- Factor static code analysis via Pyflakes and Pylint into your planning.
- Unless otherwise stated assume the user is using the latest version of the language and any packages.
- Think about any changes you're making code you're generating
  - Double check that you're not using deprecated syntax.
  - consider "is this a change I should be making NOW or am I deviating from the plan?"

### Method Size and Complexity
- Keep methods under 25 lines of Python code
- Use helper methods to break down complex logic
- Aim for a maximum cyclomatic complexity of 10 per method
- Each method should have a single responsibility

### Modularity
- Maintain proper modularity by:
  - Using one file per class.
  - Creating sub modules
- Keep your code DRY, and use helpers for common patterns and void duplication.

### Naming Conventions
- Use descriptive method names that indicate what the method does
- Use consistent naming patterns across similar components
- Prefix private methods with underscore
- Use type hints consistently

  ### Error Handling
- Use custom exception classes for different error types
- Handle API specific exceptions appropriately
- Provide clear error messages that help with troubleshooting
- Log errors with context information

  ### Async Implementation
- Use async methods for IO-bound operations (like API calls)
- Avoid mixing sync and async code
- Use asyncio.gather for parallel operations when applicable
- Consider rate limiting for API calls that have rate limits