# Quickstart Guide: Todo CLI Application

## Running the Application

1. Ensure you have Python 3.10+ installed on your system
2. Navigate to the project root directory
3. Run the application with the following command:
   ```
   python src/main.py
   ```
4. The CLI menu will appear, prompting you to select an option

## Available Commands

Once the application is running, you'll see a menu with the following options:

1. **Add Task**: Create a new task by providing a title and optional description
2. **View Tasks**: Display all tasks with their ID, title, description, and completion status
3. **Update Task**: Modify an existing task by providing its ID and new details
4. **Delete Task**: Remove a task by providing its ID
5. **Mark Complete/Incomplete**: Toggle the completion status of a task by providing its ID
6. **Exit**: Quit the application

## Example Usage

1. Select "Add Task" and enter a title like "Buy groceries" and an optional description
2. Select "View Tasks" to see your newly added task
3. Select "Mark Complete/Incomplete" to change the task's status
4. Select "Exit" when you're done

## Error Handling

- If you enter an invalid menu option, the application will prompt you again
- If you try to operate on a non-existent task ID, you'll receive an appropriate error message
- Empty titles are not allowed when adding or updating tasks

## Development

To run tests:
```
pytest tests/
```

The application stores all data in memory only, so all tasks will be lost when the application exits.