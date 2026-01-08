"""
Unit tests for the TaskService.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

import pytest
from src.services.task_service import TaskService
from src.models.task import Task


def test_create_task():
    """Test creating a new task."""
    service = TaskService()
    
    task = service.create_task("Test Task", "Test Description")
    
    assert isinstance(task, Task)
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed == False
    assert len(service.tasks) == 1


def test_create_task_required_title():
    """Test that creating a task requires a title."""
    service = TaskService()
    
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        service.create_task("")
    
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        service.create_task("   ")  # Only whitespace


def test_get_all_tasks():
    """Test getting all tasks."""
    service = TaskService()
    
    # Initially empty
    assert service.get_all_tasks() == []
    
    # Add tasks
    service.create_task("Task 1")
    service.create_task("Task 2")
    
    all_tasks = service.get_all_tasks()
    assert len(all_tasks) == 2
    assert all_tasks[0].title == "Task 1"
    assert all_tasks[1].title == "Task 2"


def test_get_task_by_id():
    """Test getting a task by its ID."""
    service = TaskService()
    
    # Create tasks
    task1 = service.create_task("Task 1")
    task2 = service.create_task("Task 2")
    
    # Retrieve by ID
    retrieved_task = service.get_task_by_id(task1.id)
    assert retrieved_task is not None
    assert retrieved_task.id == task1.id
    assert retrieved_task.title == "Task 1"
    
    # Try to retrieve non-existent task
    non_existent = service.get_task_by_id(999)
    assert non_existent is None


def test_update_task():
    """Test updating an existing task."""
    service = TaskService()
    
    # Create a task
    original_task = service.create_task("Original Title", "Original Description")
    original_id = original_task.id
    
    # Update the task
    updated_task = service.update_task(original_id, "Updated Title", "Updated Description")
    
    assert updated_task is not None
    assert updated_task.id == original_id
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"
    assert updated_task.completed == False  # Should remain unchanged


def test_update_task_partial():
    """Test updating only title or description of a task."""
    service = TaskService()
    
    # Create a task
    original_task = service.create_task("Original Title", "Original Description")
    original_id = original_task.id
    
    # Update only the title
    updated_task = service.update_task(original_id, title="Updated Title Only")
    
    assert updated_task is not None
    assert updated_task.title == "Updated Title Only"
    assert updated_task.description == "Original Description"  # Should remain unchanged
    
    # Update only the description
    updated_task2 = service.update_task(original_id, description="Updated Description Only")
    
    assert updated_task2 is not None
    assert updated_task2.title == "Updated Title Only"  # Should remain unchanged
    assert updated_task2.description == "Updated Description Only"


def test_update_nonexistent_task():
    """Test updating a non-existent task."""
    service = TaskService()
    
    result = service.update_task(999, "New Title", "New Description")
    
    assert result is None


def test_update_task_empty_title():
    """Test that updating a task with an empty title raises an error."""
    service = TaskService()
    
    # Create a task
    original_task = service.create_task("Original Title")
    original_id = original_task.id
    
    # Try to update with empty title
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        service.update_task(original_id, "")


def test_delete_task():
    """Test deleting a task."""
    service = TaskService()
    
    # Create tasks
    task1 = service.create_task("Task 1")
    task2 = service.create_task("Task 2")
    
    # Verify both tasks exist
    assert len(service.get_all_tasks()) == 2
    
    # Delete one task
    deleted = service.delete_task(task1.id)
    
    assert deleted is True
    assert len(service.get_all_tasks()) == 1
    assert service.get_task_by_id(task1.id) is None
    assert service.get_task_by_id(task2.id) is not None


def test_delete_nonexistent_task():
    """Test deleting a non-existent task."""
    service = TaskService()
    
    deleted = service.delete_task(999)
    
    assert deleted is False


def test_mark_task_completed():
    """Test marking a task as completed."""
    service = TaskService()
    
    # Create an incomplete task
    task = service.create_task("Test Task")
    assert task.completed is False
    
    # Mark as completed
    marked = service.mark_task_completed(task.id)
    
    assert marked is True
    assert service.get_task_by_id(task.id).completed is True


def test_mark_task_incomplete():
    """Test marking a task as incomplete."""
    service = TaskService()
    
    # Create a task and mark as completed
    task = service.create_task("Test Task")
    service.mark_task_completed(task.id)
    assert task.completed is True
    
    # Mark as incomplete
    marked = service.mark_task_incomplete(task.id)
    
    assert marked is True
    assert service.get_task_by_id(task.id).completed is False


def test_mark_nonexistent_task():
    """Test marking completion status of a non-existent task."""
    service = TaskService()
    
    completed_result = service.mark_task_completed(999)
    incomplete_result = service.mark_task_incomplete(999)
    
    assert completed_result is False
    assert incomplete_result is False