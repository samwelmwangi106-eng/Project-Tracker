
# PROJECT TRACKER TEST FILE
# Run with:
# python -m pytest -v


from lib.models import User, Project, Task

# USER TESTS

def test_user_creation():

    user = User(
        1,
        "Samwel",
        "sam@gmail.com"
    )

    assert user.get_user_id() == 1
    assert user.get_name() == "Samwel"
    assert user.get_email() == "sam@gmail.com"


def test_user_set_name():

    user = User(
        1,
        "Samwel",
        "sam@gmail.com"
    )

    user.set_name("John")

    assert user.get_name() == "John"


def test_user_set_email():

    user = User(
        1,
        "Samwel",
        "sam@gmail.com"
    )

    user.set_email("john@gmail.com")

    assert user.get_email() == "john@gmail.com"


def test_user_to_dict():

    user = User(
        1,
        "Samwel",
        "sam@gmail.com"
    )

    expected = {
        "user_id": 1,
        "name": "Samwel",
        "email": "sam@gmail.com"
    }

    assert user.to_dict() == expected


# PROJECT TESTS

def test_project_creation():

    project = Project(
        1,
        "School System",
        1
    )

    assert project.get_project_id() == 1
    assert project.get_title() == "School System"
    assert project.get_owner_id() == 1


def test_project_set_title():

    project = Project(
        1,
        "Old Title",
        1
    )

    project.set_title("New Title")

    assert project.get_title() == "New Title"


def test_project_to_dict():

    project = Project(
        1,
        "School System",
        1
    )

    expected = {
        "project_id": 1,
        "title": "School System",
        "owner_id": 1
    }

    assert project.to_dict() == expected

# TASK TESTS

def test_task_creation():

    task = Task(
        1,
        "Design Login Page",
        1
    )

    assert task.get_task_id() == 1
    assert task.get_title() == "Design Login Page"
    assert task.get_project_id() == 1
    assert task.get_status() == "Pending"


def test_task_set_status():

    task = Task(
        1,
        "Design Login Page",
        1
    )

    task.set_status("Done")

    assert task.get_status() == "Done"


def test_task_to_dict():

    task = Task(
        1,
        "Design Login Page",
        1
    )

    expected = {
        "task_id": 1,
        "title": "Design Login Page",
        "project_id": 1,
        "status": "Pending"
    }

    assert task.to_dict() == expected