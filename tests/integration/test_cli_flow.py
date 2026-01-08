"""
Integration tests for the CLI flow.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

import pytest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.cli.cli_interface import CLIInterface


def test_add_task_integration():
    """Test adding a task through the CLI interface."""
    cli = CLIInterface()
    
    # Mock user input for title and description
    with patch('builtins.input', side_effect=['Test Task Title', 'Test Task Description']):
        # Capture printed output
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.add_task()
            
            # Check that the task was added
            tasks = cli.task_service.get_all_tasks()
            assert len(tasks) == 1
            assert tasks[0].title == "Test Task Title"
            assert tasks[0].description == "Test Task Description"
            assert tasks[0].completed is False


def test_view_tasks_integration():
    """Test viewing tasks through the CLI interface."""
    cli = CLIInterface()
    
    # Add a task first
    cli.task_service.create_task("Test Task", "Test Description")
    
    # Capture printed output
    with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
        cli.view_tasks()
        
        output = mock_stdout.getvalue()
        
        # Check that the task details are in the output
        assert "Test Task" in output
        assert "Test Description" in output


def test_update_task_integration():
    """Test updating a task through the CLI interface."""
    cli = CLIInterface()
    
    # Add a task first
    original_task = cli.task_service.create_task("Original Title", "Original Description")
    
    # Mock user input for task ID, new title, and new description
    with patch('builtins.input', side_effect=[str(original_task.id), "Updated Title", "Updated Description"]):
        # Capture printed output
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.update_task()
            
            # Check that the task was updated
            updated_task = cli.task_service.get_task_by_id(original_task.id)
            assert updated_task is not None
            assert updated_task.title == "Updated Title"
            assert updated_task.description == "Updated Description"


def test_delete_task_integration():
    """Test deleting a task through the CLI interface."""
    cli = CLIInterface()
    
    # Add a task first
    task_to_delete = cli.task_service.create_task("Task to Delete", "Description")
    
    # Mock user input for task ID
    with patch('builtins.input', side_effect=[str(task_to_delete.id)]):
        # Capture printed output
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.delete_task()
            
            # Check that the task was deleted
            assert cli.task_service.get_task_by_id(task_to_delete.id) is None
            assert len(cli.task_service.get_all_tasks()) == 0


def test_mark_task_status_integration():
    """Test marking task status through the CLI interface."""
    cli = CLIInterface()
    
    # Add a task first
    task = cli.task_service.create_task("Status Test Task", "Description")
    assert task.completed is False  # Initially incomplete
    
    # Mock user input for task ID and status choice (C for complete)
    with patch('builtins.input', side_effect=[str(task.id), "C"]):
        # Capture printed output
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.mark_task_status()
            
            # Check that the task status was updated to completed
            updated_task = cli.task_service.get_task_by_id(task.id)
            assert updated_task is not None
            assert updated_task.completed is True


def test_cli_run_main_loop_exit():
    """Test the main CLI loop with exit command."""
    cli = CLIInterface()
    
    # Mock user input to select exit option
    with patch('builtins.input', side_effect=['6']):  # Option 6 is exit
        # Capture printed output
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.run()
            
            output = mock_stdout.getvalue()
            # Check that the exit message is in the output
            assert "Goodbye!" in output