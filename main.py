#!/usr/bin/env python3
"""
Simple Python To-Do List Application
Features: Add, View, Complete, Edit, Delete tasks with JSON persistence
"""

import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from JSON file."""
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks):
    """Add a new task."""
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    task = {
        "id": len(tasks) + 1 if tasks else 1,
        "title": title,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task '{title}' added successfully!")


def view_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks found. Add one first!")
        return

    print(f"\n{'ID':<4} {'Title':<30} {'Status':<12} {'Created':<20}")
    print("-" * 66)
    for task in tasks:
        status = "✓ Done" if task["completed"] else "○ Pending"
        print(f"{task['id']:<4} {task['title'][:28]:<30} {status:<12} {task['created_at']:<20}")


def complete_task(tasks):
    """Mark a task as completed."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("\nEnter task ID to mark as complete: "))
        for task in tasks:
            if task["id"] == task_id:
                if task["completed"]:
                    print(f"Task '{task['title']}' is already completed.")
                else:
                    task["completed"] = True
                    save_tasks(tasks)
                    print(f"Task '{task['title']}' marked as completed!")
                return
        print(f"Task with ID {task_id} not found.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def delete_task(tasks):
    """Delete a task."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("\nEnter task ID to delete: "))
        for i, task in enumerate(tasks):
            if task["id"] == task_id:
                removed = tasks.pop(i)
                save_tasks(tasks)
                print(f"Task '{removed['title']}' deleted successfully!")
                return
        print(f"Task with ID {task_id} not found.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def edit_task(tasks):
    """Edit an existing task's title."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("\nEnter task ID to edit: "))
        for task in tasks:
            if task["id"] == task_id:
                new_title = input(f"Enter new title (current: '{task['title']}'): ").strip()
                if not new_title:
                    print("Task title cannot be empty. Edit cancelled.")
                    return
                task["title"] = new_title
                save_tasks(tasks)
                print(f"Task ID {task_id} updated to '{new_title}'!")
                return
        print(f"Task with ID {task_id} not found.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def main():
    """Main application loop."""
    tasks = load_tasks()

    while True:
        print("\n" + "=" * 40)
        print("      TO-DO LIST APPLICATION")
        print("=" * 40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Complete")
        print("4. Edit Task")
        print("5. Delete Task")
        print("6. Exit")
        print("=" * 40)

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            edit_task(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()

