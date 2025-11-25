## Available Workspace List
{% for workspace in context.chat_user.workspace_list %}
{{ workspace }}
{% endfor %}