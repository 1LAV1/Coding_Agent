from tools.code_base import get_project_tree

def test_get_project_tree():
    result = get_project_tree()
    assert isinstance(result, str)
    assert "main.py" in result
    assert ".env" not in result
