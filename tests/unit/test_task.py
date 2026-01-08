"""
Unit tests for the Task model.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

import pytest
from src.models.task import Task


def test_task_creation():
    """Test creating a new Task instance."""
    task = Task(id=1, title="Test Task", description="Test Description", completed=False)
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed == False


def test_task_default_values():
    """Test Task creation with default values."""
    task = Task(id=2, title="Simple Task")
    
    assert task.id == 2
    assert task.title == "Simple Task"
    assert task.description == ""
    assert task.completed == False


def test_task_repr():
    """Test the string representation of a Task."""
    task = Task(id=3, title="Sample Task", description="Sample Description", completed=True)
    repr_str = repr(task)
    
    assert "Task(id=3" in repr_str
    assert "title='Sample Task'" in repr_str
    assert "description='Sample Description'" in repr_str
    assert "completed=True" in repr_str


def test_task_to_dict():
    """Test converting a Task to dictionary."""
    task = Task(id=4, title="Dict Task", description="Dict Description", completed=False)
    task_dict = task.to_dict()
    
    assert task_dict['id'] == 4
    assert task_dict['title'] == "Dict Task"
    assert task_dict['description'] == "Dict Description"
    assert task_dict['completed'] == False