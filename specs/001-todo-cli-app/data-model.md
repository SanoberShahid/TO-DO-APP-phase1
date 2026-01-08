# Data Model: Todo CLI Application

## Task Entity

### Attributes
- **id**: Integer (auto-incremented, unique identifier)
- **title**: String (required, non-empty)
- **description**: String (optional, can be empty/null equivalent)
- **completed**: Boolean (default: false)

### Relationships
- No relationships with other entities (standalone entity)

### Validation Rules
- `title` must be provided and not empty when creating a task
- `id` must be unique across all tasks
- `completed` defaults to `false` when creating a new task

### State Transitions
- A task can transition from `completed=false` to `completed=true` (mark as complete)
- A task can transition from `completed=true` to `completed=false` (mark as incomplete)

## TaskService

### Responsibilities
- Manage the collection of Task entities in memory
- Provide CRUD operations for tasks
- Handle auto-incrementing ID assignment
- Validate task data before operations

### Operations
- `create_task(title, description)`: Creates a new task with auto-incremented ID
- `get_all_tasks()`: Returns all tasks
- `get_task_by_id(id)`: Returns a specific task or null if not found
- `update_task(id, title, description)`: Updates an existing task
- `delete_task(id)`: Removes a task from the collection
- `mark_task_completed(id)`: Sets completed status to true
- `mark_task_incomplete(id)`: Sets completed status to false