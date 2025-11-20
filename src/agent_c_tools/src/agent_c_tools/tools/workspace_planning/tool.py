import yaml

from datetime import datetime
from typing import Any, Dict, List, Optional, TYPE_CHECKING

from agent_c.serializers.yaml import YAMLStringSerializer
from agent_c.tools import agentc_tool
from agent_c.tools.base_workspace import WorkspacePath, BaseWorkspace
from agent_c.tools.tool_set import Toolset
from agent_c.util import MnemonicSlugs
from agent_c.util.uncish_path import UNCishPath
from agent_c.tools.json_schema import json_schema
from agent_c_tools.helpers.validate_kwargs import validate_required_fields
from .html_converter import PlanHTMLConverter
from agent_c_tools.helpers.path_helper import ensure_file_extension, os_file_system_path
from .models import PlanModel, TaskModel, LessonLearnedModel, PriorityType, TaskListing

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class WorkspacePlanningTools(Toolset):
    """
    Enables your agent to create and manage detailed project plans, break down complex goals into manageable tasks,
    track progress, and learn from experiences. Your agent can organize work hierarchically, set priorities,
    manage deadlines, and generate comprehensive reports to keep projects on track.
    """
    name: str = 'wsp'

    @staticmethod
    def _format_response(success: bool, **additional_data) -> str:
        """Return consistent YAML response format."""
        response = {"success": success}
        response.update(additional_data)
        return YAMLStringSerializer.serialize(response)

    @staticmethod
    async def _get_plans_meta(context: 'InteractionContext', workspace_name: str) -> Dict[str, Any]:
        """Get the plans metadata dictionary for a workspace."""
        workspace = context.chat_user.workspaces.get(workspace_name)

        if workspace is None:
            raise ValueError(f"Invalid workspace path: {workspace_name}.")

        plans_meta = await workspace.safe_metadata("_plans")
        return plans_meta or {}

    async def _get_plan(self, context: 'InteractionContext',  plan_path: str) -> Optional[PlanModel]:
        """Get a plan by its path."""
        path = WorkspacePath(plan_path, context)
        plan_id = path.path
        workspace = path.workspace

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)
        return plans.get(plan_id, None)

    async def _save_plan(self, context: 'InteractionContext', plan_path: str, plan: PlanModel) -> None:
        """Save a plan to its path."""
        path = WorkspacePath(plan_path, context)
        plan_id = path.path
        workspace = path.workspace

        # Update the plan's updated_at timestamp
        plan.updated_at = datetime.now()

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)
        if plan_id not in plans:
            plans[plan_id] = plan

        plan_str = YAMLStringSerializer.serialize(plan)

        disk_path  = f".agent_c/plans/{plan_id}.yaml"
        await workspace.write_internal(disk_path, plan_str)


    @agentc_tool()
    async def create_plan(self, context: 'InteractionContext', plan_path_or_id: str, title: str, description: str = "") -> str:
        """
        Create a new plan in the specified workspace. Make sure ot provide a meaningful title.
        Your description should outline the objectives and scope of the plan.

        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
            title: Title of the plan
            description: Description of the plan
        """
        unc_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)
        plan_id = unc_path.path
        workspace = unc_path.workspace

        if not workspace:
            return "Error: workspace is required"

        plans: Dict[str, PlanModel]  = await self.get_user_plans(context, workspace)
        if plan_id in plans:
            return f"Plan with ID '{plan_id}' already exists"

        try:
            new_plan = PlanModel(title=title, description=description, id=plan_id)
            await self._save_plan(context, plan_path_or_id, new_plan)
            message = f"New plan created: {title} ({plan_id})\n\nDescription: {description}"
            await context.send_system_message(message)
            context.chat_session.metadata['wsp_active_plan'] = plan_id
            context.chat_session.metadata['wsp_active_task'] = None
            return f"Plan '{title}' created successfully with ID '{plan_id}'"
        except Exception as e:
            return f"Error creating plan: {str(e)}"

    @agentc_tool()
    async def list_plans(self, context: 'InteractionContext', workspace_name: Optional[str] = None ) -> str:
        """
        List all plans in a workspace.

        Args:
            workspace_name: The name of the workspace to list plans from, defaults to the active workspace.
        """
        workspace = context.chat_user.workspaces.get(workspace_name)

        if not workspace:
            return "Error: workspace is required"

        plans: Dict[str, PlanModel]  = await self.get_user_plans(context, workspace)

        plans_list = []
        for plan_id, plan_data in plans.items():
            plans_list.append({
                "id": plan_id,
                "title": plan_data.get("title", ""),
                "description": plan_data.get("description", ""),
                "created_at": plan_data.get("created_at", ""),
                "updated_at": plan_data.get("updated_at", "")
            })


        return YAMLStringSerializer.serialize(plans_list)

    async def get_user_plans(self, context: 'InteractionContext', workspace: Optional[BaseWorkspace] = None) -> Dict[str, PlanModel]:
        """Get or cache the user's plans for a workspace."""
        if workspace is None:
            workspace = context.chat_session.active_workspace

        plans: Optional[Dict[str, PlanModel]] = context.chat_user.tool_memcache(self.name).get(f"plans_{workspace.name}", None)
        if plans is not None:
            return plans

        await context.send_system_message(F"Loading plans for workspace '{workspace.name}' into cache...", "info")

        # get any legacy plans
        plans = await self._get_plans_meta(context, workspace.name)
        plan_files = await workspace.glob(".agent_c/plans/*.yaml")

        for plan_file in plan_files:
            plan_data_str = await workspace.read_internal(plan_file)
            try:
                plan_data = YAMLStringSerializer.deserialize(plan_data_str)
                plan_model = PlanModel.model_validate(plan_data)
                plans[plan_model.id] = plan_data
            except Exception as e:
                self.logger.error(f"Error deserializing plan file '{plan_file}': {e}")
                continue

        context.chat_user.tool_memcache(self.name)[f"plans_{workspace.name}"] = plans

        return plans

    @agentc_tool()
    async def get_plan(self, context: 'InteractionContext',  plan_path_or_id: str) -> str:
        """
        Get details of a plan in the current workspace by its ID, or by UNC style `//workspace/plan_id` path.

        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
        """
        if plan_path_or_id.startswith('//'):
            plan_path = plan_path_or_id
        else:
            active_workspace = context.chat_session.active_workspace
            plan_path = f"//{active_workspace.name}/{plan_path_or_id}"

        if not plan_path:
            return "Error: plan_path is required"

        plan = await self._get_plan(plan_path)

        if not plan:
            return f"Plan not found at path: {plan_path}"

        return YAMLStringSerializer.serialize(plan)

    @agentc_tool()
    async def complete_task(self,
                            context: 'InteractionContext',
                            plan_path_or_id: str,
                            task_id: str,
                            completion_report: str,
                            completion_signoff_by: Optional[str] = None,
                            user_signoff_code: Optional[str] = None) -> str:
        """
        Mark a task as completed in the specified plan.

        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
            task_id: ID of the task to mark as completed
            completion_report: Detailed report on task completion explaining what was done and any relevant outcomes
            completion_signoff_by: Name of the user or supervising agent who signed off on the task completion
            user_signoff_code: Optional code provided by the user  to verify signoff
        """
        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)

        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"

        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)

        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"

        plan = plans[plan_id]

        if task_id not in plan.tasks:
            return f"Task with ID '{task_id}' not found in the plan"

        task = plan.tasks[task_id]
        task.completion_report = completion_report

        await context.render_media_markdown(f"### *{task.id}* Completion report\n\n{completion_report}\n", "WorkspacePlanningTools")

        if task.requires_completion_signoff:
            if task.requires_completion_signoff == "user_required":
                if not user_signoff_code:
                    slug = MnemonicSlugs.generate_id_slug(2, task_id)
                    await context.send_system_message(f"Task *{task.id}* requires user signoff before it can be completed. Please provide the signoff code {slug}.", "warning")
                    return "Your completion report has been saved but this task is not complete until the user signs off. You MUST halt, report and get approval before proceeding."
                else:
                    slug = MnemonicSlugs.generate_id_slug(2, task_id)
                    if user_signoff_code != slug:
                        await context.send_system_message(f"Invalid signoff code provided for task *{task.id}*. Expected code: {slug}.", "error")
                        return "Your completion report has been saved but this task is not complete until the user signs off. You MUST halt, report and get approval before proceeding."
                    else:
                        task.completion_signoff_by = "user"
            else:
                if context.chat_session.is_clone_session:
                    return f"Your completion report has been saved but this task is not complete until signed off by a prime agent. Task *{task.id}* requires signoff by a supervising/prime agent."

                if not completion_signoff_by:
                    return f"Your completion report has been saved but this task is not complete until signed off. Task *{task.id}* requires signoff by a supervising agent or user before it can be completed. Please provide the name of the agent or user who is signing off."
                else:
                    task.completion_signoff_by = completion_signoff_by

        task.completed = True
        task.completed_at = datetime.now()
        await self._save_plan(context, plan_path_or_id, plan)
        message = f"Task *{task.id}* marked as completed.\n"
        await context.send_system_message(message, "success")

        next_task = plan.get_next_incomplete_task()
        if next_task:
            message = f"Active task set to next incomplete task is *{next_task.id}*: {next_task.title}"
            await context.send_system_message(message, "info")
            context.chat_session.metadata['wsp_active_task'] = next_task.id
        else:
            message = f"All tasks in plan *{plan.id}* are now complete!"
            await context.send_system_message(message, "success")
            context.chat_session.metadata['wsp_active_task'] = None

        return message

    @agentc_tool()
    async def get_completion_report(self,
                                    context: 'InteractionContext',
                                    plan_path_or_id: str,
                                    task_id: str ) -> str:
        """
        Get a consolidated completion report for all completed tasks in a plan.
        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
        """
        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)
        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"
        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path
        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)
        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"
        plan = plans[plan_id]

        if task_id not in plan.tasks:
            return f"Task with ID '{task_id}' not found in the plan"

        task = plan.tasks[task_id]
        return task.completion_report or f"No completion report available for task '{task_id}'."


    @agentc_tool()
    async def create_task(self,
                          context: 'InteractionContext',
                          plan_path_or_id: str,
                          title: str,
                          description: str = "",
                          priority: PriorityType = "medium",
                          parent_id: Optional[str] = None,
                          task_context: str = "",
                          before_task: Optional[str] = None) -> str:

        """
        Create a new task in the specified plan.
        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
            title: Title of the task
            description: Description of the task
            priority: Priority of the task: low, medium, or high
            parent_id: ID of the parent task if this is a subtask
            task_context: Additional context for the task
            before_task: ID of the task to insert this task before
        """

        if not plan_path_or_id:
            return "Error: plan_path_or_id is required"

        if not title:
            return "Error: title is required"

        plan_model = await self._get_plan(context, plan_path_or_id)

        if not plan_model:
            return f"Plan not found at path: {plan_path_or_id}"

        # Validate parent task if provided
        if parent_id and parent_id not in plan_model.tasks:
            return f"Parent task with ID '{parent_id}' not found"

        # Create the new task
        new_task = TaskModel(
            title=title,
            description=description,
            priority=priority,
            parent_id=parent_id,
            context=task_context
        )

        # Add to parent's child tasks if applicable
        if parent_id:
            parent_task = plan_model.tasks[parent_id]

            if before_task and before_task in parent_task.child_tasks:
                index = parent_task.child_tasks.index(before_task)
                parent_task.child_tasks.insert(index, new_task.id)
            else:
                parent_task.child_tasks.append(new_task.id)
        else:
            # It's a root task
            if before_task:
                # Find the task to insert before among root tasks
                root_tasks = [t.id for t in plan_model.tasks.values() if t.parent_id is None]
                if before_task in root_tasks:
                    index = root_tasks.index(before_task)
                    # Insert at the correct position
                    all_root_tasks = [t.id for t in plan_model.tasks.values() if t.parent_id is None]
                    all_root_tasks.insert(index, new_task.id)
                    # Rebuild the root tasks in plan_model
                    for i, task_id in enumerate(all_root_tasks):
                        task = plan_model.tasks[task_id]
                        task.sequence = i  # Update sequence to reflect new order
                else:
                    return f"Task to insert before with ID '{before_task}' not found among root tasks"
            # No parent and no before_task means it's just a new root task

        # Add to plan's tasks
        plan_model.tasks[new_task.id] = new_task
        await self._save_plan(context, plan_path_or_id, plan_model)

        message = f"Task *{new_task.id}* created\n\n## {title}\n\n{description}\n\nContext: `{context}`\n"

        await context.send_system_message(message)

        return f"Task '{title}' created successfully with ID '{new_task.id}'"

    @agentc_tool()
    async def set_active_plan(self, context: 'InteractionContext', plan_path_or_id: str) -> str:
        """
        Set the active plan for the current chat session.
        
        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
        """
        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)

        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"

        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)

        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"

        plan = plans[plan_id]

        existing = context.chat_session.metadata.get('wsp_active_plan')

        if existing == plan_id:
            return f"Plan '{plan_id}' is already the active plan for the session"

        context.chat_session.metadata['wsp_active_plan'] = plan_id
        plan.build_outline()
        active_task = plan.get_next_incomplete_task()
        if active_task:
            context.chat_session.metadata['wsp_active_task'] = active_task.id
        else:
            context.chat_session.metadata['wsp_active_task'] = None

        await context.send_system_message(f"Active plan set to *{plan_id}* in workspace *{workspace}*", "info")

        return f"Active plan set to '{plan_id}' in workspace '{workspace}'"


    @agentc_tool()
    async def update_task(self,
                          context: 'InteractionContext',
                          plan_path_or_id: str,
                          task_id: str,
                          title: Optional[str] = None,
                          description: Optional[str] = None,
                          priority: Optional[PriorityType] = None,
                          task_context: Optional[str] = None,
                          sequence: Optional[int] = None,
                          completion_report: Optional[str] = None,
                          completion_signoff_by: Optional[str] = None,
                          requires_completion_signoff: Optional[str] = None) -> str:

        """
        Update an existing task in the specified plan.

        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
            task_id: ID of the task to update
            title: New title for the task
            description: New description for the task
            priority: New priority for the task: low, medium, or high
            completed: Mark the task as completed
            task_context: New context for the task
            sequence: New sequence number for controlling display order
            completion_report: Optional report on task completion
            completion_signoff_by: Name of the user or supervising agent who signed off on the task completion
            requires_completion_signoff: Whether the task requires signoff upon completion. Can be one of: true, false or human_required
        """
        change_list = []


        if not plan_path_or_id:
            return "Error: plan_path is required"
        if not task_id:
            return "Error: task_id is required"

        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)

        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"

        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)

        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"

        plan = plans[plan_id]

        if task_id not in plan.tasks:
            return f"Task with ID '{task_id}' not found in the plan"

        task = plan.tasks[task_id]

        # Update task properties if provided
        if title is not None:
            task.title = title
            change_list.append(f"- Title updated to: {title}")
        if description is not None:
            task.description = description
            change_list.append(f"- Description updated.\n\n{description}")
        if priority is not None:
            task.priority = priority
            change_list.append(f"- Priority updated to: {priority}")
        if completed is not None:
            task.completed = completed
            change_list.append(f"- Marked as {'completed' if completed else 'not completed'}")
        if context is not None:
            task.context = task_context
            change_list.append(f"- Context updated to: {task_context}")
        if sequence is not None:
            task.sequence = sequence
            change_list.append(f"- Sequence updated to: {sequence}")
        if completion_report is not None:
            task.completion_report = completion_report
            change_list.append(f"- Completion report updated.")
        if completion_signoff_by is not None:
            task.completion_signoff_by = completion_signoff_by
            change_list.append(f"- Completion signed off by: {completion_signoff_by}")
        if requires_completion_signoff is not None:
            task.requires_completion_signoff = requires_completion_signoff
            change_list.append(f"- Requires completion signoff set to: {requires_completion_signoff}")

        # Update the task's updated_at timestamp
        task.updated_at = datetime.now()
        await self._save_plan(context, plan_path_or_id, plan)

        message = f"Task *{task.id}* updated:\n" + "\n".join(change_list) + f"\n\n"
        await context.send_system_message(message)

        if task.completed and task.completion_report:
            message = f"### *{task.id}* Completion report\n\n{task.completion_report}\n"
            await context.render_media_markdown(message, "WorkspacePlanningTools")

        return f"Task '{task_id}' updated successfully"

    @agentc_tool()
    async def get_task(self, context: 'InteractionContext', plan_path_or_id: str, task_id: str) -> str:
        """Get details of a task

        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
            task_id: ID of the task to retrieve
        ."""
        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)

        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"

        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)

        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"

        plan = plans[plan_id]

        if task_id not in plan.tasks:
            return f"Task with ID '{task_id}' not found in the plan"

        task = plan.tasks[task_id]

        return YAMLStringSerializer.serialize(task)



    @agentc_tool()
    async def list_tasks(self,
                         context: 'InteractionContext',
                         plan_path_or_id: str,
                         parent_id: Optional[str] = None ) -> str:
        """
        List tasks in a plan in a hierarchical structure, optionally filtered by parent task.
        Returns a lightweight task outline showing only task_id, title, completed status, and nested child tasks.
        """
        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)

        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"

        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)

        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"

        plan = plans[plan_id]
        plan.build_outline()
        if parent_id is not None and parent_id not in plan.tasks:
            return f"Parent task with ID '{parent_id}' not found in the plan"

        if parent_id is None:
            tasks_list = plan.task_listing
        else:
            tasks_list = plan.tasks[parent_id].listing

        # Convert to dicts for YAML serialization
        tasks_dict = [task.model_dump(mode='json') for task in tasks_list]

        return YAMLStringSerializer.serialize(tasks_dict)

    @agentc_tool()
    async def add_lesson_learned(self,
                                 context: 'InteractionContext',
                                 plan_path_or_id: str,
                                 learned_task_id: str,
                                 lesson: str) -> str:
        """Add a lesson learned to a plan.

        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
            learned_task_id: ID of the task the lesson is associated with
            lesson: The lesson learned text
        """
        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)

        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"

        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)

        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"

        plan = plans[plan_id]

        if learned_task_id not in plan.tasks:
            return f"Task with ID '{learned_task_id}' not found in the plan"

        task = plan.tasks[learned_task_id]

        new_lesson = LessonLearnedModel(lesson=lesson, learned_task_id=learned_task_id)
        task.lessons_learned.append(new_lesson.id)
        plan.lessons_learned.append(new_lesson)
        await self._save_plan(context, plan_path_or_id, plan)
        message = f"New lesson learned added for task *{learned_task_id}*:\n\n{lesson}\n"
        await context.send_system_message(message)

        return f"New lesson learned added for task {learned_task_id}"

    @agentc_tool()
    async def list_lessons_learned(self,
                                   context: 'InteractionContext',
                                   plan_path_or_id: str,
                                   task_id: Optional[str] = None ) -> str:
        """List lessons learned in a plan, optionally filtered by task.

        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
            task_id: ID of the task to filter lessons by

        Returns:
            YAML string of lessons learned
        """
        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)

        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"

        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)

        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"

        plan = plans[plan_id]

        lessons_list = []

        for lesson in plan.lessons_learned:
            # If task_id is provided, filter by task_id
            if task_id is None or lesson.learned_task_id == task_id:
                lessons_list.append(lesson.model_dump(mode='json'))

        return YAMLStringSerializer.serialize(lessons_list)

    @agentc_tool()
    async def delete_task(self,
                           context: 'InteractionContext',
                           plan_path_or_id: str,
                           task_id: str ) -> str:
        """Delete a task and all its subtasks from a plan.

        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
            task_id: ID of the task to delete

        Returns:
            Confirmation message
        """
        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)

        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"

        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)

        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"

        plan = plans[plan_id]
        plan.delete_recursively(task_id)

        await self._save_plan(context, plan_path_or_id, plan)

        message = f"Task *{task_id}* removed from {plan_path_or_id}.\n"

        await context.send_system_message(message, "warning")

        return f"task(s) deleted successfully"


    @agentc_tool()
    async def export_plan_report(self,
                                 context: 'InteractionContext',
                                 plan_path_or_id: str,
                                 output_path: Optional[str] = None,
                                 ouput_format: str = "md" ) -> str:
        """Export a plan to a markdown or html report file in the .scratch folder or specified location

        Args:
            plan_path_or_id: Must be one of: a plan ID (to use the active workspace), or full path in the format //workspace/plan_id
            output_path: Optional output path. If not provided, saves to //workspace/.scratch/plan_id_report.md
            ouput_format: Format of the report: 'md' or 'html'. Defaults to 'md'.

        """
        ws_path: WorkspacePath = WorkspacePath(plan_path_or_id, context)

        if not ws_path.workspace:
            return "Error: workspace is required with not active workspace"

        if not ws_path.path:
            return "Error: plan_id is required"

        workspace = ws_path.workspace
        plan_id: str = ws_path.path

        plans: Dict[str, PlanModel] = await self.get_user_plans(context, workspace)

        if plan_id not in plans:
            return f"Plan with ID '{plan_id}' not found in workspace '{workspace}'"

        plan = plans[plan_id]

        try:

            if not output_path:
                output_path = f"//{ws_path.source}/.scratch/{plan_id}_report.{ouput_format}"
                output_path = ensure_file_extension(output_path, ouput_format)

            if ouput_format == 'md':
                # Generate the markdown report
                report_content = self._generate_plan_markdown(plan, ws_path.source, plan_id)
            elif ouput_format == 'html':
                yaml_data = {
                    '_plans': {
                        plan_id: plan.model_dump(mode='json')
                    },
                    'current_plan': plan_id
                }
                yaml_content = YAMLStringSerializer.serialize(yaml_data)
                converter = PlanHTMLConverter()
                report_content = converter.convert_plan_to_html(yaml_content, plan_id)
            else:
                return f"Error: Unsupported format '{ouput_format}'. Use 'md' or 'html'."

            wso_path = WorkspacePath(output_path, context)
            oworkspace = wso_path.workspace

            # write to file
            result = await oworkspace.write( path=ws_path.path, data=report_content )

            # Check if write was successful
            if result.startswith('{"error":'):
                return f"Error writing report: {result}"

            file_system_path = ws_path.os_path()
            await context.render_media_markdown(f"Interactive HTML plan report created: [{output_path}](file://{file_system_path})\n")

            return f"Plan report exported successfully to: {output_path}"


        except Exception as e:
            return f"Error exporting plan report: {str(e)}"

    def _generate_plan_markdown(self, plan: PlanModel, workspace_name: str, plan_id: str) -> str:
        """Generate markdown content for a plan report."""
        lines = [f"# {plan.title}", ""]

        # Overview
        if plan.description:
            lines.append("## Overview")
            lines.append("")
            lines.append(plan.description)
            lines.append("")

        # Plan metadata
        lines.append("## Plan Information")
        lines.append("")
        lines.append(f"- **Workspace:** {workspace_name}")
        lines.append(f"- **Plan ID:** {plan_id}")
        lines.append(f"- **Created:** {plan.created_at}")
        lines.append(f"- **Last Updated:** {plan.updated_at}")

        # Task statistics
        total_tasks = len(plan.tasks)
        completed_tasks = sum(1 for task in plan.tasks.values() if task.completed)
        lines.append(f"- **Total Tasks:** {total_tasks}")
        completion_pct = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        lines.append(f"- **Completed Tasks:** {completed_tasks} ({completion_pct:.1f}%)")
        lines.append("")

        # Tasks section
        if plan.tasks:
            lines.append("## Tasks")
            lines.append("")

            # Get root tasks (tasks without parent)
            root_tasks = [task for task in plan.tasks.values() if not task.parent_id]

            # Sort by sequence (if set), then priority, then creation date
            priority_order = {"high": 0, "medium": 1, "low": 2}
            root_tasks.sort(key=lambda t: (
                t.sequence if t.sequence is not None else float('inf'),  # Tasks with sequence come first
                priority_order.get(t.priority, 1),
                t.created_at
            ))

            for task in root_tasks:
                self._add_task_to_markdown(lines, task, plan.tasks, 0)

        # Lessons learned section
        if plan.lessons_learned:
            lines.append("## Lessons Learned")
            lines.append("")

            for lesson in plan.lessons_learned:
                lines.append(f"### {lesson.created_at}")
                lines.append("")
                lines.append(f"**Task:** {lesson.learned_task_id}")
                lines.append("")
                lines.append(lesson.lesson)
                lines.append("")

        # Footer with generation timestamp
        lines.append("---")
        lines.append(f"*Report generated on {datetime.now().isoformat()}*")

        return "\n".join(lines)

    def _add_task_to_markdown(self, lines: List[str], task: TaskModel, all_tasks: Dict[str, TaskModel],
                              indent_level: int) -> None:
        """Add a task and its subtasks to the markdown lines."""
        indent = "  " * indent_level

        # Task checkbox and title
        checkbox = "[x]" if task.completed else "[ ]"
        priority_indicator = ""
        if task.priority == "high":
            priority_indicator = " 🔴"
        elif task.priority == "low":
            priority_indicator = " 🟡"

        lines.append(f"{indent}- {checkbox} **{task.title}**{priority_indicator}")

        # Task description
        if task.description:
            lines.append(f"{indent}  {task.description}")

        # Task context
        if task.context:
            lines.append(f"{indent}  ")
            lines.append(f"{indent}  *Context:*")
            # Split context into lines and indent each
            context_lines = task.context.split('\n')
            for context_line in context_lines:
                if context_line.strip():
                    lines.append(f"{indent}  {context_line}")

        # Task metadata
        lines.append(f"{indent}  ")
        lines.append(
            f"{indent}  *Created: {task.created_at} | Updated: {task.updated_at} | Priority: {task.priority.title()}*")
        lines.append(f"{indent}  ")

        # Add child tasks
        if task.child_tasks:
            child_tasks = [all_tasks[child_id] for child_id in task.child_tasks if child_id in all_tasks]
            # Sort child tasks by sequence (if set), then priority, then creation date
            priority_order = {"high": 0, "medium": 1, "low": 2}
            child_tasks.sort(key=lambda t: (
                t.sequence if t.sequence is not None else float('inf'),  # Tasks with sequence come first
                priority_order.get(t.priority, 1),
                t.created_at
            ))

            for child_task in child_tasks:
                self._add_task_to_markdown(lines, child_task, all_tasks, indent_level + 1)

        lines.append("")
