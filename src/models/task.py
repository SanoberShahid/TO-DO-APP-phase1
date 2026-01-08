"""
Task model representing a single to-do item.
"""
class Task:
    """
    Represents a single to-do item with id, title, description, and completion status.
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Required title of the task
        description (str): Optional description of the task
        completed (bool): Completion status of the task (default False)
    """
    
    def __init__(self, id, title, description="", completed=False):
        """
        Initialize a new Task instance.
        
        Args:
            id (int): Unique identifier for the task
            title (str): Required title of the task
            description (str, optional): Optional description of the task. Defaults to "".
            completed (bool, optional): Completion status of the task. Defaults to False.
        """
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
    
    def __repr__(self):
        """
        String representation of the Task object.
        
        Returns:
            str: String representation of the Task object
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"
    
    def to_dict(self):
        """
        Convert the Task object to a dictionary.
        
        Returns:
            dict: Dictionary representation of the Task object
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }