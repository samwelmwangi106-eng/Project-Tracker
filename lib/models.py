import json
import os


# ==========================================
# USER CLASS
# ==========================================
class User:

    def __init__(self, user_id, name, email):
        self._user_id = user_id
        self._name = name
        self._email = email

    # ----------------------------
    # GETTERS
    # ----------------------------
    def get_user_id(self):
        return self._user_id

    def get_name(self):
        return self._name

    def get_email(self):
        return self._email

    # ----------------------------
    # SETTERS
    # ----------------------------
    def set_name(self, name):
        if len(name) < 2:
            raise ValueError("Name too short")
        self._name = name

    def set_email(self, email):
        if "@" not in email:
            raise ValueError("Invalid email")
        self._email = email

    # ----------------------------
    # CONVERT TO DICTIONARY
    # ----------------------------
    def to_dict(self):
        return {
            "user_id": self._user_id,
            "name": self._name,
            "email": self._email
        }


# ==========================================
# PROJECT CLASS
# ==========================================
class Project:

    def __init__(self, project_id, title, owner_id):
        self._project_id = project_id
        self._title = title
        self._owner_id = owner_id

    # GETTERS
    def get_project_id(self):
        return self._project_id

    def get_title(self):
        return self._title

    def get_owner_id(self):
        return self._owner_id

    # SETTERS
    def set_title(self, title):
        if len(title) < 2:
            raise ValueError("Title too short")
        self._title = title

    # TO DICTIONARY
    def to_dict(self):
        return {
            "project_id": self._project_id,
            "title": self._title,
            "owner_id": self._owner_id
        }


# ==========================================
# TASK CLASS
# ==========================================
class Task:

    def __init__(self, task_id, title, project_id, status="Pending"):
        self._task_id = task_id
        self._title = title
        self._project_id = project_id
        self._status = status

    # GETTERS
    def get_task_id(self):
        return self._task_id

    def get_title(self):
        return self._title

    def get_project_id(self):
        return self._project_id

    def get_status(self):
        return self._status

    # SETTERS
    def set_status(self, status):
        if status not in ["Pending", "In Progress", "Done"]:
            raise ValueError("Invalid status")
        self._status = status

    # TO DICTIONARY
    def to_dict(self):
        return {
            "task_id": self._task_id,
            "title": self._title,
            "project_id": self._project_id,
            "status": self._status
        }


# ==========================================
# FILE HANDLING (FILE IO)
# ==========================================
def load_data(filename):

    if not os.path.exists(filename):
        return []

    with open(filename, "r") as file:
        return json.load(file)


def save_data(filename, data):

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)