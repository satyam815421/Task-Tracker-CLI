# Task Tracker CLI
Task Tracker is a simple CLI tool used to track and manage tasks.

## Installation
Run the below command on your terminal to install this CLI tool and use it.
```bash
pip install git+https://github.com/satyam815421/Task-Tracker-CLI.git
```
## Features
* Add, Update, and Delete tasks
* Mark a task as in progress or done
* List all tasks
* List all tasks that are done, todo or in-progress
* Save tasks to a json file named _"tasktracker.json"_

## Usage
```bash
# Adding a new task
task-cli add "Buy groceries"
# Output: Task added successfully (ID: 1)

# Updating and deleting tasks
task-cli update 1 "Buy groceries and cook dinner"
task-cli delete 1

# Marking a task as in progress or done
task-cli mark-in-progress 1
task-cli mark-done 1

# Listing all tasks
task-cli list

# Listing tasks by status
task-cli list done
task-cli list todo
task-cli list in-progress
```
## Sample output
```bash
task-cli list

Id    Description          Status     CreatedAt                 UpdatedAt                
-----------------------------------------------------------------------------------
1     Buy  Groceries       todo       2026-06-25 13:05:46       2026-06-25 13:05:46
```
