"""
CLI interface for the Todo CLI Application.
"""
from services.task_service import TaskService


class CLIInterface:
    """
    CLI interface class to handle user interactions with the task management system.
    """
    
    def __init__(self):
        """
        Initialize the CLI interface with a TaskService instance.
        """
        self.task_service = TaskService()
    
    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n===== Todo CLI Application =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("===============================")
    
    def get_user_choice(self):
        """
        Get the user's menu choice.
        
        Returns:
            str: The user's menu choice
        """
        return input("Enter your choice (1-6): ").strip()
    
    def run(self):
        """
        Main loop to run the CLI application.
        """
        print("Welcome to the Todo CLI Application!")
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.mark_task_status()
            elif choice == "6":
                print("Thank you for using the Todo CLI Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
    
    def add_task(self):
        """
        Handle adding a new task.
        """
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()
        
        if not title:
            print("Error: Task title cannot be empty.")
            return
        
        description = input("Enter task description (optional): ").strip()
        
        try:
            task = self.task_service.create_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def view_tasks(self):
        """
        Handle viewing all tasks.
        """
        print("\n--- View All Tasks ---")
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            print("No tasks found.")
            return
        
        print(f"{'ID':<4} {'Title':<20} {'Description':<30} {'Status':<10}")
        print("-" * 70)
        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            print(f"{task.id:<4} {task.title[:19]:<20} {task.description[:29]:<30} {status:<10}")
    
    def update_task(self):
        """
        Handle updating an existing task.
        """
        print("\n--- Update Task ---")
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        # Check if task exists
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        print(f"Updating task: {existing_task.title}")
        
        # Get new title (or keep existing if empty input)
        new_title_input = input(f"Enter new title (leave empty to keep '{existing_task.title}'): ").strip()
        new_title = new_title_input if new_title_input else None
        
        # Get new description (or keep existing if empty input)
        new_description_input = input(f"Enter new description (leave empty to keep '{existing_task.description}'): ").strip()
        new_description = new_description_input if new_description_input else None
        
        try:
            updated_task = self.task_service.update_task(task_id, new_title, new_description)
            if updated_task:
                print("Task updated successfully.")
            else:
                print("Error: Failed to update task.")
        except ValueError as e:
            print(f"Error: {e}")
    
    def delete_task(self):
        """
        Handle deleting a task.
        """
        print("\n--- Delete Task ---")
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        deleted = self.task_service.delete_task(task_id)
        if deleted:
            print("Task deleted successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.")
    
    def mark_task_status(self):
        """
        Handle marking a task as complete or incomplete.
        """
        print("\n--- Mark Task Status ---")
        try:
            task_id = int(input("Enter task ID: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        # Check if task exists
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        print(f"Current status for '{existing_task.title}': {'Completed' if existing_task.completed else 'Pending'}")
        
        while True:
            status_choice = input("Mark as (C)omplete or (I)ncomplete? ").strip().lower()
            if status_choice in ['c', 'complete']:
                marked = self.task_service.mark_task_completed(task_id)
                if marked:
                    print("Task marked as complete.")
                else:
                    print("Error: Failed to mark task as complete.")
                break
            elif status_choice in ['i', 'incomplete']:
                marked = self.task_service.mark_task_incomplete(task_id)
                if marked:
                    print("Task marked as incomplete.")
                else:
                    print("Error: Failed to mark task as incomplete.")
                break
            else:
                print("Invalid choice. Please enter 'C' for complete or 'I' for incomplete.")