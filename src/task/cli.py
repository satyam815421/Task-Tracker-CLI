from argparse import ArgumentParser
import json
from datetime import datetime

class TaskStorage:
    def __init__(self, fname="tasktracker.json"):
        self.fname = fname

    def read_task(self):
        try:
            with open(self.fname, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def write_task(self, task):
        with open(self.fname, "w") as f:
            json.dump(task, f, indent=3)

class TaskTracker:
    def __init__(self, storage):
        self.storage = storage
        self.tasks = self.storage.read_task()

    def add_task(self, description):
        if self.tasks:
            task_id = max(task["task_id"] for task in self.tasks) + 1
        else:
            task_id = 1
        task = {
            "task_id" : task_id, 
            "description" : description,
            "status": "todo",
            "created" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "updated" : datetime.now().strftime("%Y-%m-%d %H:%M:%S") }
        self.tasks.append(task)
        self.storage.write_task(self.tasks)
        return task_id

    def update_task(self, task_id, description):
        for task in self.tasks:
            if task["task_id"] == task_id:
                task["description"] = description
                task["updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.storage.write_task(self.tasks)
                return True

    def delete_task(self, task_id):
        for ind, task in enumerate(self.tasks):
            if task["task_id"] == task_id:
                del self.tasks[ind]
                self.storage.write_task(self.tasks)
                return True

    def mark_progress(self, task_id):
        for task in self.tasks:
            if task["task_id"] == task_id:
                task["status"] = "in-progress"
                task["updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.storage.write_task(self.tasks)
                return True

    def mark_done(self, task_id):
        for task in self.tasks:
            if task["task_id"] == task_id:
                task["status"] = "done"
                task["updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.storage.write_task(self.tasks)
                return True
    
    def list_task(self, status=""):
        if not status:
            return self.tasks
        return [task for task in self.tasks if task["status"]==status]


def main():
    TASK_ID_HELP = "task_id of the task"
    DESCRIPTION_HELP = "Description of the task"

    parser = ArgumentParser(prog="Task-Tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help = "Add a new task")
    add_parser.add_argument("description", help= DESCRIPTION_HELP)

    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("task_id", type= int, help= TASK_ID_HELP)
    update_parser.add_argument("description", help= DESCRIPTION_HELP)

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", type=int, help= TASK_ID_HELP)

    mark_progress_parser = subparsers.add_parser("mark-in-progress", help="Mark a task as in progress")
    mark_progress_parser.add_argument("task_id", type=int, help = TASK_ID_HELP)

    mark_done_parser = subparsers.add_parser("mark-done", help="Mark a task as done")
    mark_done_parser.add_argument("task_id", type=int, help=TASK_ID_HELP)

    list_parser = subparsers.add_parser("list", help ="List all/specifc the tasks")

    list_parser.add_argument("status", nargs="?", choices=["todo", "done", "in-progress"],
    help="Filter by status"
)

    args = parser.parse_args()

    tasksto = TaskStorage()
    tasktra = TaskTracker(tasksto)

    if args.command == "add":
        task_id = tasktra.add_task(args.description)
        print(f"Task Added Successfully (Id: {task_id})")
    
    elif args.command == "update":
        if tasktra.update_task(args.task_id, args.description):
            print("Task Updated Successfully")
        else:
            print("Error Updating Task")
    
    elif args.command == "delete":
        if tasktra.delete_task(args.task_id):
            print("Task Deleted Successfully")
        else:
            print("Error Deleting Task")

    elif args.command == "mark-in-progress":
        if tasktra.mark_progress(args.task_id):
            print("Task Marked As In Progress Successfully")
        else:
            print("Error Marking Task")

    elif args.command == "mark-done":
        if tasktra.mark_done(args.task_id):
            print("Task Marked As Done Successfully")
        else:
            print("Error Marking Task")
    
    elif args.command == "list":
        if not args.status :
            task_list = tasktra.list_task()
        else:
            task_list = tasktra.list_task(args.status)
        if not task_list:
            print("No Tasks Added Yet")
        else:
            print("\n{:<4}{:<15}{:<10}{:<25}{:<25}".format("Id", "Description", "Status", "CreatedAt", "UpdatedAt"))
            print("-"*73)
            for task in task_list:
                print("{:<4}{:<15}{:<10}{:<25}{:<25}".format(task["task_id"], task["description"][:14], task["status"], task["created"], task["updated"]))

    

if __name__ == "__main__":
    main()
