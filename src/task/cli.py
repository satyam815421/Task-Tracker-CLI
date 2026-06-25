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

def get_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

class TaskTracker:
    def __init__(self, storage):
        self.storage = storage
        self.tasks = self.storage.read_task()

    def add_task(self, description):
        if self.tasks:
            task_id = max(task["task_id"] for task in self.tasks) + 1
        else:
            task_id = 1
        now = get_time()
        task = {
            "task_id" : task_id, 
            "description" : description,
            "status": "todo",
            "created" : now,
            "updated" : now
            }
        self.tasks.append(task)
        self.storage.write_task(self.tasks)
        return task_id

    def update_task(self, task_id, description):
        for task in self.tasks:
            if task["task_id"] == task_id:
                task["description"] = description
                task["updated"] = get_time()
                self.storage.write_task(self.tasks)
                return True
        return False
        

    def delete_task(self, task_id):
        for ind, task in enumerate(self.tasks):
            if task["task_id"] == task_id:
                del self.tasks[ind]
                self.storage.write_task(self.tasks)
                return True
        return False

    def update_status(self, task_id, status):
        for task in self.tasks:
            if task["task_id"] == task_id:
                task["status"] = status
                task["updated"] = get_time()
                self.storage.write_task(self.tasks)
                return True
        return False
    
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

    storage = TaskStorage()
    tracker = TaskTracker(storage)

    if args.command == "add":
        task_id = tracker.add_task(args.description)
        print(f"Task Added Successfully (Id: {task_id})")
    
    elif args.command == "update":
        if tracker.update_task(args.task_id, args.description):
            print("Task Updated Successfully")
        else:
            print(f"Task with ID: {args.task_id} not found")
    
    elif args.command == "delete":
        if tracker.delete_task(args.task_id):
            print("Task Deleted Successfully")
        else:
            print(f"Task with ID: {args.task_id} not found")

    elif args.command == "mark-in-progress":
        if tracker.update_status(args.task_id, "in-progress"):
            print("Task Marked As In Progress Successfully")
        else:
            print(f"Task with ID: {args.task_id} not found")

    elif args.command == "mark-done":
        if tracker.update_status(args.task_id, "done"):
            print("Task Marked As Done Successfully")
        else:
            print(f"Task with ID: {args.task_id} not found")
    
    elif args.command == "list":
        if not args.status :
            task_list = tracker.list_task()
        else:
            task_list = tracker.list_task(args.status)
        if not task_list:
            print("No Tasks Added Yet")
        else:
            print("\n{:<5} {:<20} {:<10} {:<25} {:<25}".format("Id", "Description", "Status", "CreatedAt", "UpdatedAt"))
            print("-"*83)
            for task in task_list:
                print("{:<5} {:<20} {:<10} {:<25} {:<25}".format(task["task_id"], task["description"][:20], task["status"], task["created"], task["updated"]))

    

if __name__ == "__main__":
    main()
