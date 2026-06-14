import argparse
from models import User, Project, Task, load_data, save_data

USERS_FILE = "data/users.json"
PROJECTS_FILE = "data/projects.json"
TASKS_FILE = "data/tasks.json"


def main():

    # Load data
    users = load_data(USERS_FILE)
    projects = load_data(PROJECTS_FILE)
    tasks = load_data(TASKS_FILE)

    # Parser
    parser = argparse.ArgumentParser(description="Project Tracker CLI")
    subparsers = parser.add_subparsers(dest="command")

    # USERS 
    add_user = subparsers.add_parser("add-user")
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    # PROJECTS 
    add_project = subparsers.add_parser("add-project")
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--owner", required=True, type=int)

    #  TASKS 
    add_task = subparsers.add_parser("add-task")
    add_task.add_argument("--title", required=True)
    add_task.add_argument("--project", required=True, type=int)

    #VIEW
    subparsers.add_parser("view-users")
    subparsers.add_parser("view-projects")
    subparsers.add_parser("view-tasks")

    # SEARCH
    search_projects = subparsers.add_parser("search-projects")
    search_projects.add_argument("--user", required=True, type=int)

    args = parser.parse_args()

    
    # ADD USER
    
    if args.command == "add-user":

        # duplicate check
        for u in users:
            if u["email"] == args.email:
                print("User already exists.")
                return

        user_id = len(users) + 1

        user = User(user_id, args.name, args.email)

        users.append(user.to_dict())
        save_data(USERS_FILE, users)

        print("User created successfully")

    
    # ADD PROJECT
    
    elif args.command == "add-project":
        # check owner exists
        owner_exists = False

        for u in users:
            if u["user_id"] == args.owner:
                owner_exists = True
                u["project_count"] = u.get("project_count", 0) + 1
                break

        if not owner_exists:
            print("User ID not found.")
            return

        # CHECK DUPLICATE PROJECT BEFORE CREATING
        for p in projects:
            if p["title"] == args.title and p["owner_id"] == args.owner:
                print("Project already exists for this user.")
                return

        project_id = len(projects) + 1
        project = Project(project_id, args.title, args.owner)

        projects.append(project.to_dict())
        save_data(PROJECTS_FILE, projects)
        save_data(USERS_FILE, users)

        print("Project created successfully")

    # ADD TASK
    
    elif args.command == "add-task":
        # check project exists
        project_exists = any(p["project_id"] == args.project for p in projects)

        if not project_exists:
            print("Project ID not found.")
            return


        task_id = len(tasks) + 1
        task = Task(task_id, args.title, args.project)

        tasks.append(task.to_dict())
        save_data(TASKS_FILE, tasks)

        print("Task created successfully")

    
    # VIEW USERS
    
    elif args.command == "view-users":
        for user in users:
            print(user)

    # VIEW PROJECTS
    elif args.command == "view-projects":
        for project in projects:
            print(project)

    
    # VIEW TASKS
    
    elif args.command == "view-tasks":
        for task in tasks:
            print(task)

    
    # SEARCH PROJECTS

    elif args.command == "search-projects":

        found = False

        for project in projects:
            if project["owner_id"] == args.user:
                print(project)
                found = True

        if not found:
            print("No projects found.")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()