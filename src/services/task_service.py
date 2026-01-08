"""
TaskService class to manage the collection of Task entities in memory.
"""
from models.task import Task


class TaskService:
    """
    Service class to manage the collection of Task entities in memory.
    Provides CRUD operations for tasks and handles auto-incrementing ID assignment.
    """
    
    def __init__(self):
        """
        Initialize the TaskService with an empty list of tasks and an ID counter.
        """
        self.tasks = []
        self.next_id = 1
    
    def create_task(self, title, description=""):
        """
        Create a new task with auto-incremented ID.
        
        Args:
            title (str): Required title of the task
            description (str, optional): Optional description of the task. Defaults to "".
            
        Returns:
            Task: The newly created Task object
            
        Raises:
            ValueError: If title is empty or None
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        
        task = Task(id=self.next_id, title=title.strip(), description=description.strip())
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def get_all_tasks(self):
        """
        Get all tasks in the collection.
        
        Returns:
            list: List of all Task objects
        """
        return self.tasks.copy()
    
    def get_task_by_id(self, task_id):
        """
        Get a specific task by its ID.
        
        Args:
            task_id (int): ID of the task to retrieve
            
        Returns:
            Task: The Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id, title=None, description=None):
        """
        Update an existing task.
        
        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task. Defaults to None.
            description (str, optional): New description for the task. Defaults to None.
            
        Returns:
            Task: The updated Task object if successful, None if task not found
            
        Raises:
            ValueError: If title is provided but is empty
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None
        
        # Validate title if provided
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()
        
        # Update description if provided
        if description is not None:
            task.description = description.strip()
        
        return task
    
    def delete_task(self, task_id):
        """
        Remove a task from the collection.
        
        Args:
            task_id (int): ID of the task to delete
            
        Returns:
            bool: True if task was deleted, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        
        self.tasks.remove(task)
        return True
    
    def mark_task_completed(self, task_id):
        """
        Set the completion status of a task to True.
        
        Args:
            task_id (int): ID of the task to mark as completed
            
        Returns:
            bool: True if task was marked as completed, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        
        task.completed = True
        return True
    
    def mark_task_incomplete(self, task_id):
        """
        Set the completion status of a task to False.
        
        Args:
            task_id (int): ID of the task to mark as incomplete
            
        Returns:
            bool: True if task was marked as incomplete, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        
        task.completed = False
        return True