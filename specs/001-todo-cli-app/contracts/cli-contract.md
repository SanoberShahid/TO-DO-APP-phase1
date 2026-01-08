# CLI API Contract: Todo CLI Application

## Overview
This document defines the contract for the CLI interface of the Todo CLI Application. It specifies the expected inputs, outputs, and behaviors for each CLI command.

## Commands

### 1. Add Task
**Input**: 
- Title (required string)
- Description (optional string)

**Output**:
- Success: Confirmation message with the created task's ID
- Error: Error message if title is empty

**Behavior**: Creates a new task with an auto-incremented ID and sets completed status to false.

### 2. View Tasks
**Input**: None

**Output**:
- List of all tasks with ID, title, description, and completion status
- If no tasks exist, a message indicating so

**Behavior**: Displays all tasks in the in-memory collection.

### 3. Update Task
**Input**:
- Task ID (integer)
- New title (optional string)
- New description (optional string)

**Output**:
- Success: Confirmation message
- Error: Error message if task ID doesn't exist or if title is empty

**Behavior**: Updates the specified task with new values if provided.

### 4. Delete Task
**Input**:
- Task ID (integer)

**Output**:
- Success: Confirmation message
- Error: Error message if task ID doesn't exist

**Behavior**: Removes the specified task from the collection.

### 5. Mark Complete/Incomplete
**Input**:
- Task ID (integer)
- Status (complete/incomplete flag)

**Output**:
- Success: Confirmation message
- Error: Error message if task ID doesn't exist

**Behavior**: Updates the completion status of the specified task.

### 6. Exit
**Input**: None

**Output**: None

**Behavior**: Terminates the application gracefully.

## Error Handling
- Invalid menu selections should result in a prompt to try again
- Invalid task IDs should result in an appropriate error message
- Empty titles during add/update should result in an error message
- All error messages should be user-friendly and clear

## Data Validation
- Task titles must not be empty
- Task IDs must be integers that exist in the collection
- Descriptions can be empty strings