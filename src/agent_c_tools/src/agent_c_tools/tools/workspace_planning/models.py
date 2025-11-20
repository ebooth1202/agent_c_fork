from threading import active_count
from typing import Dict, List, Literal, Optional, Any
from typing import Dict, List, Literal, Optional
from datetime import datetime
from pydantic import BaseModel, Field, field_serializer, model_validator, field_validator

from agent_c.util import MnemonicSlugs

# Task Priority type
PriorityType = Literal["low", "medium", "high"]

class TaskListing(BaseModel):
    """Lightweight model for listing tasks in a hierarchical structure."""
    child_tasks: List['TaskListing'] = Field(default_factory=list, description="Child tasks in hierarchical structure")
    task_model: 'TaskModel' = Field(None, description="Optional full TaskModel for detailed information", exclude=True)
    id: str = Field(default="", description="Task ID")
    title: str = Field(default="", description="Task title")
    description: str = Field(default="", description="Task description")
    completed: bool = Field(default=False, description="Whether the task is completed")

    @property
    def is_leaf(self) -> bool:
        """Returns True if the task has no child tasks."""
        return len(self.child_tasks) == 0

    @property
    def active(self):
        """Returns True if this task is the active task."""
        return self.task_model.active if self.task_model else False

    @property
    def lessons_learned(self) -> List[str]:
        """Returns the list of lesson IDs associated with this task."""
        return self.task_model.lessons_learned if self.task_model else []

    @model_validator(mode='before')
    def validate_model(cls, values):
        if 'task_model' in values and values['task_model'] is not None:
            task_model: 'TaskModel' = values['task_model']
            values['task_id'] = task_model.id
            values['title'] = task_model.title
            values['completed'] = task_model.completed
        return values

    def model_post_init(self, context: Any, /) -> None:
        self.task_model.listing = self

    def to_md(self):
        """Convert the task listing to a markdown representation."""
        if self.completed:
            status = "✅"
        elif self.active:
            status = "🛠️"
        else:
            status = "📆"

        md = f"- {status} **{self.title}** (ID: {self.task_id})\n"
        for child in self.child_tasks:
            child_md = child.to_md().replace("\n", "\n  ")
            md += f"  {child_md}\n"
        return md

    def __format__(self, format_spec):
        if format_spec == "md":
            return self.to_md()
        return super().__format__(format_spec)

class TaskModel(BaseModel):
    """Model for a task or subtask within a plan."""
    id: str = Field(default_factory=lambda: MnemonicSlugs.generate_slug(2))
    title: str
    description: str = ""
    priority: PriorityType = "medium"
    completed: bool = False
    parent_id: Optional[str] = None
    context: str = ""
    child_tasks: List[str] = Field(default_factory=list)
    sequence: Optional[int] = Field(default=None, description="Optional sequence number for ordering tasks", exclude=True)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    completion_report: Optional[str] = None  # Report on task completion
    completion_signoff_by: Optional[str] = None
    requires_completion_signoff: Optional[str] = Field(default="true", description="Whether task requires signoff.  Maye be one of 'true', false' of 'human_required'")
    prior_task_id: Optional[str] = Field(default=None, description="For linking to prior tasks")
    next_task_id: Optional[str] = Field(default=None, description="For linking to next tasks")
    listing: Optional[TaskListing] = Field(None, description="Hierarchical listing of this task and its subtasks", exclude=True)
    lessons_learned: List[str] = Field(default_factory=list, description="IDs of lessons learned associated with this task")
    active: bool = Field(default=False, description="Whether this task is the current active task")

    @field_serializer('created_at', 'updated_at')
    def serialize_datetime(self, dt: datetime) -> str:
        return dt.isoformat()

    def to_md(self):
        """Convert the task to a markdown representation."""
        if self.completed:
            status = "✅"
        elif self.active:
            status = "🛠️"
        else:
            status = "📆"

        md = f"## Task: **{self.title}** (ID: {self.task_id}) {status}\n"
        if self.active:
            md += f"{self.description}\n"

        if self.completion_report:
            md += f"**Completion Report:** {self.completion_report}\n"
        if self.lessons_learned:
            md += f"**Lessons Learned IDs:** {', '.join(self.lessons_learned)}\n"
        return md

    def __format__(self, format_spec):
        if format_spec == "md":
            return self.to_md()

        return super().__format__(format_spec)


class LessonLearnedModel(BaseModel):
    """Model for a lesson learned within a plan."""
    id: str = Field(default_factory=lambda: MnemonicSlugs.generate_slug(1))
    lesson: str
    learned_task_id: str
    created_at: datetime = Field(default_factory=datetime.now)
    
    @field_serializer('created_at')
    def serialize_datetime(self, dt: datetime) -> str:
        return dt.isoformat()

    def to_md(self):
        """Convert the lesson learned to a markdown representation."""
        md = f"### Lesson Learned (ID: {self.id})\n{self.lesson}\n"
        return md

    def __format__(self, format_spec):
        if format_spec == "md":
            return self.to_md()
        return super().__format__(format_spec)


class PlanModel(BaseModel):
    """Model for a plan that contains tasks and lessons learned."""
    id: str = Field(default_factory=lambda: MnemonicSlugs.generate_slug(2))
    title: str
    description: str = ""
    tasks: Dict[str, TaskModel] = Field(default_factory=dict)
    lessons_learned: List[LessonLearnedModel] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    current_task_id: Optional[str] = Field(None, description="The ID of the current task in the plan")
    task_listing: List[TaskListing] = Field(default_factory=list, description="Hierarchical listing of tasks", exclude=True)

    def set_current_task(self, task_id: str):
        """Sets the current task by ID."""
        if self.current_task_id:
            self.current_task.active = False
            self.current_task_id = task_id
            self.current_task.active = self.current_task is not None
        else:
            self.current_task_id = task_id
            self.current_task.active = self.current_task is not None

    def build_outline(self, rebuild: bool = False):
        """Builds the hierarchical task listing structure for the plan."""
        if len(self.task_listing) == 0 or rebuild:
            self.task_listing = self._build_task_listing()
    
    @field_serializer('created_at', 'updated_at')
    def serialize_datetime(self, dt: datetime) -> str:
        return dt.isoformat()

    @property
    def have_current_task(self) -> bool:
        """Returns True if there is a current task set."""
        return self.current_task_id is not None and self.current_task_id in self.tasks

    @property
    def current_task(self):
        """Returns the current task based on current_task_id."""
        if self.current_task_id and self.current_task_id in self.tasks:
            return self.tasks[self.current_task_id]
        return None

    @property
    def next_task(self) -> Optional[TaskModel]:
        """Returns the next task in sequence after the current task."""
        if self.current_task and self.current_task.next_task_id:
            return self.tasks.get(self.current_task.next_task_id)
        return None

    @property
    def prior_task(self) -> Optional[TaskModel]:
        """Returns the prior task in sequence before the current task."""
        if self.current_task and self.current_task.prior_task_id:
            return self.tasks.get(self.current_task.prior_task_id)
        return None

    @property
    def completed_tasks(self) -> List[TaskModel]:
        """Returns a list of completed tasks."""
        return [task for task in self.tasks.values() if task.completed]

    @property
    def pending_tasks(self) -> List[TaskModel]:
        """Returns a list of pending (not completed) tasks."""
        return [task for task in self.tasks.values() if not task.completed]

    def _build_task_listing(self, parent_id: Optional[str] = None) -> List[TaskListing]:
        """Build hierarchical task listing structure with proper sequence ordering.

        Args:
            parent_id: Parent task ID to build subtree for, or None for root tasks

        Returns:
            List of TaskListing objects, sorted by sequence if present
        """
        tasks = [
            task for task in self.tasks.values()
            if task.parent_id == parent_id
        ]

        # Sort by sequence (None values go to the end)
        tasks.sort(key=lambda t: (t.sequence is None, t.sequence if t.sequence is not None else 0))

        # Build TaskListing objects with recursive child tasks
        result = []
        for task in tasks:
            listing = TaskListing(task_model=task, child_tasks=self._build_task_listing(task.id))
            result.append(listing)

        return result

    def delete_recursively(self, task_id: str):
        """Deletes a task and all its subtasks recursively from the plan.

        Args:
            task_id: ID of the task to delete
        """
        if task_id not in self.tasks:
            return

        task_to_delete = self.tasks.get(task_id)

        parent_id = task_to_delete.parent_id if task_to_delete else None
        # Find all child tasks
        child_task_ids = [
            t.id for t in self.tasks.values()
            if t.parent_id == task_id
        ]

        # Recursively delete child tasks
        for child_id in child_task_ids:
            self.delete_recursively(child_id)

        if parent_id and parent_id in self.tasks:
            parent_task = self.tasks[parent_id]
            if task_id in parent_task.child_tasks:
                parent_task.child_tasks.remove(task_id)

        # Finally, delete the task itself
        del self.tasks[task_id]
        self.build_outline(rebuild=True)