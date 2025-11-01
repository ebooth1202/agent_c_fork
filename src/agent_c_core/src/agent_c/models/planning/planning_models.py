from typing import Dict, List, Optional
from datetime import datetime
from pydantic import BaseModel, Field, field_serializer

from agent_c.util import MnemonicSlugs


class TaskListing(BaseModel):
    """Lightweight model for listing tasks in a hierarchical structure."""
    task_id: str = Field(..., description="The id field from the TaskModel")
    title: str = Field(..., description="The title field from the TaskModel")
    completed: bool = Field(..., description="The completed field from the TaskModel")
    child_tasks: List['TaskListing'] = Field(default_factory=list, description="Child tasks in hierarchical structure")


class TaskModel(BaseModel):
    """Model for a task or subtask within a plan."""
    id: str = Field(default_factory=lambda: MnemonicSlugs.generate_slug(2))
    title: str
    description: str = ""
    completed: bool = False
    parent_id: Optional[str] = None
    context: str = ""
    child_tasks: List[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    completion_report: Optional[str] = None  # Report on task completion
    completion_signoff_by: Optional[str] = None
    requires_completion_signoff: Optional[str] = Field(default="true", description="Whether task requires signoff.  Maye be one of 'true', false' of 'human_required'")

    @field_serializer('created_at', 'updated_at')
    def serialize_datetime(self, dt: datetime) -> str:
        return dt.isoformat()

    def add_child_task(self, child_task_id: str, insert_before_task_id: Optional[str] = None) -> None:
        """Add a child task to this task."""
        if insert_before_task_id and insert_before_task_id in self.child_tasks:
            index = self.child_tasks.index(insert_before_task_id)
            self.child_tasks.insert(index, child_task_id)
        else:
            self.child_tasks.append(child_task_id)

        self.updated_at = datetime.now()


class LessonLearnedModel(BaseModel):
    """Model for a lesson learned within a plan."""
    id: str = Field(default_factory=lambda: MnemonicSlugs.generate_slug(1))
    lesson: str
    learned_task_id: str
    created_at: datetime = Field(default_factory=datetime.now)
    
    @field_serializer('created_at')
    def serialize_datetime(self, dt: datetime) -> str:
        return dt.isoformat()


class PlanModel(BaseModel):
    """Model for a plan that contains tasks and lessons learned."""
    id: str = Field(default_factory=lambda: MnemonicSlugs.generate_slug(2))
    title: str = Field(..., description="Title of the plan")
    description: str = Field("", description="Description of the plan")
    phases: List[str] = Field(default_factory=list, description="Task IDs for the top level phases in the plan")
    tasks: Dict[str, TaskModel] = Field(default_factory=dict)
    lessons_learned: List[LessonLearnedModel] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

    def add_phase(self, phase_task: TaskModel, insert_before_phase_id: Optional[str] = None) -> None:
        """Add a new phase to the plan."""
        self.tasks[phase_task.id] = phase_task
        if insert_before_phase_id and insert_before_phase_id in self.phases:
            index = self.phases.index(insert_before_phase_id)
            self.phases.insert(index, phase_task.id)
        else:
            self.phases.append(phase_task.id)

        self.updated_at = datetime.now()

    def add_child_task(self, parent_task_id: str, child_task: TaskModel, insert_before_task_id: Optional[str] = None) -> None:
        """Add a child task to a parent task within the plan."""
        if parent_task_id not in self.tasks:
            raise ValueError(f"Parent task with id {parent_task_id} does not exist in the plan.")

        parent_task = self.tasks[parent_task_id]
        parent_task.add_child_task(child_task.id, insert_before_task_id)
        self.tasks[child_task.id] = child_task
        child_task.parent_id = parent_task_id

        self.updated_at = datetime.now()

    def get_task_phase(self, task_id: str) -> Optional[str]:
        """Get the phase id for a given task id."""
        current_task = self.tasks.get(task_id)
        while current_task:
            if current_task.id in self.phases:
                return current_task.id
            if current_task.parent_id is None:
                break

            current_task = self.tasks.get(current_task.parent_id)

        return None

    def _find_next_unfinished_task(self, task: TaskModel) -> Optional[TaskModel]:
        if not task.completed:
            return task

        for child_task_id in task.child_tasks:
            child_task = self.tasks[child_task_id]
            next_task = self._find_next_unfinished_task(child_task)
            if next_task:
                return next_task

        return None

    def _find_last_completed_task(self, task: TaskModel, last_completed: Optional[TaskModel]) -> Optional[TaskModel]:
        if task.completed:
            last_completed = task

        for child_task_id in task.child_tasks:
            child_task = self.tasks[child_task_id]
            last_completed = self._find_last_completed_task(child_task, last_completed)

        return last_completed

    @property
    def next_unfinished_task(self) -> Optional[TaskModel]:
        """Get the next unfinished task in the plan."""
        for phase_id in self.phases:
            phase_task = self.tasks[phase_id]
            next_task = self._find_next_unfinished_task(phase_task)
            if next_task:
                return next_task
        return None

    @property
    def next_unfinished_task_id(self) -> str:
        """Get the id of the next unfinished task in the plan, or an empty string if all tasks are complete."""
        next_task = self.next_unfinished_task
        return next_task.id if next_task else ""

    @property
    def last_completed_task(self) -> Optional[TaskModel]:
        """Get the last completed task in the plan."""
        last_completed = None
        for phase_id in self.phases:
            phase_task = self.tasks[phase_id]
            last_completed = self._find_last_completed_task(phase_task, last_completed)
        return last_completed


    @property
    def last_completed_task_id(self) -> str:
        """Get the id of the last completed task in the plan, or an empty string if no tasks are complete."""
        last_task = self.last_completed_task
        return last_task.id if last_task else ""
    
    @field_serializer('created_at', 'updated_at')
    def serialize_datetime(self, dt: datetime) -> str:
        return dt.isoformat()

