# Todo CLI Application

A simple command-line interface (CLI) application for managing to-do tasks with full CRUD functionality. The application stores all data in memory only, with no persistence to files or databases.

## Features

- Add new tasks with title and optional description
- View all tasks with their ID, title, description, and completion status
- Update existing tasks by ID
- Delete tasks by ID
- Mark tasks as complete or incomplete

## Requirements

- Python 3.10 or higher

## Installation

1. Clone or download the repository
2. Navigate to the project directory

## Usage

To run the application:

```bash
python src/main.py
```

The CLI menu will appear, prompting you to select an option:

1. **Add Task**: Create a new task by providing a title and optional description
2. **View Tasks**: Display all tasks with their ID, title, description, and completion status
3. **Update Task**: Modify an existing task by providing its ID and new details
4. **Delete Task**: Remove a task by providing its ID
5. **Mark Complete/Incomplete**: Toggle the completion status of a task by providing its ID
6. **Exit**: Quit the application

## Project Structure

```
src/
├── main.py              # Entry point for the application
├── models/
│   └── task.py          # Task model definition
├── services/
│   └── task_service.py  # Business logic for task operations
└── cli/
    └── cli_interface.py # CLI menu and user interaction logic

tests/
├── unit/
│   ├── test_task.py     # Unit tests for Task model
│   └── test_task_service.py # Unit tests for TaskService
└── integration/
    └── test_cli_flow.py # Integration tests for CLI flows
```

## Testing

To run the tests:

```bash
pytest tests/
```

## Architecture

The application follows a modular architecture with clear separation of concerns:

- **Models**: Define the data structures (Task model)
- **Services**: Contain the business logic (TaskService)
- **CLI**: Handle user interactions and interface (CLIInterface)

## Data Model

- **Task**: Represents a single to-do item with:
  - `id`: Integer (auto-incremented, unique identifier)
  - `title`: String (required, non-empty)
  - `description`: String (optional, can be empty)
  - `completed`: Boolean (default: false)