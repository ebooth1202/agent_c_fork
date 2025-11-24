{% if workspaces %}
**Workspace Details:**
{% for ws in workspaces %}
- {{ ws.name }}{% if ws.name == context.chat_session.active_workspace.name %} (active){% endif %}
{% endfor %}
{% endif %}
