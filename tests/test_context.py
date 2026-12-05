
from agent.context import ProjectContext
from tools.code_base import get_project_tree
from tools.git_tools import get_changed_files


def test_project_context_initialization():
    pc = ProjectContext()

    assert "project_tree" in pc.context
    assert "changed_files" in pc.context
    assert "recent_files" in pc.context
    assert pc.context["recent_files"] == {}


def test_add_file():
    pc = ProjectContext()

    pc.add_file("tools/calculator.py", "def calculator(): pass")

    assert "tools/calculator.py" in pc.context["recent_files"]
    assert pc.context["recent_files"]["tools/calculator.py"] == "def calculator(): pass"


def test_add_file_updates_existing_file():
    pc = ProjectContext()

    pc.add_file("tools/calculator.py", "old content")
    pc.add_file("tools/calculator.py", "new content")

    assert pc.context["recent_files"]["tools/calculator.py"] == "new content"


def test_remove_file():
    pc = ProjectContext()

    pc.add_file("tools/calculator.py", "some content")
    pc.remove_file("tools/calculator.py")

    assert "tools/calculator.py" not in pc.context["recent_files"]


def test_remove_nonexistent_file():
    pc = ProjectContext()

    pc.remove_file("tools/unknown.py")

    assert pc.context["recent_files"] == {}


def test_refresh():
    pc = ProjectContext()

    old_tree = pc.context["project_tree"]

    pc.refresh()

    assert pc.context["project_tree"] == get_project_tree()
    assert pc.context["changed_files"] == get_changed_files()
    assert pc.context["recent_files"] == {}

def test_get_file_path_empty_output():
        pc = ProjectContext()
        result = pc.get_file_paths("")

        assert result == []


def test_get_file_path_multiple_files():
    pc = ProjectContext()
    git_output = (
        " M tools/calculator.py\n"
        " M tools/search.py\n"
        "?? tools/new_file.py\n"
        " D tools/old_file.py"
    )

    result = pc.get_file_paths(git_output)

    assert result == [
        "tools/calculator.py",
        "tools/search.py",
        "tools/new_file.py",
        "tools/old_file.py"
    ]


def test_get_file_path_blank_lines():
    pc = ProjectContext()
    git_output = " M tools/calculator.py\n\n?? tools/new_file.py\n"

    result = pc.get_file_paths(git_output)

    assert result == [
        "tools/calculator.py",
        "tools/new_file.py"
    ]
