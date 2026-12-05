
from pathlib import Path
import pytest

from tools.search import find_files, find_symbols,search_text



def test_search():
    directory=Path("./").resolve()
    result = find_files(directory)

    assert isinstance(result, list)
    assert len(result) > 0
    assert all(file.suffix == ".py" for file in result)


def test_search_nonexistent_directory():
    with pytest.raises(ValueError):
        find_files("./this_directory_does_not_exist")


def test_search_outside_workspace():
    outside_directory = Path("C:/Users").resolve()

    with pytest.raises(ValueError):
        find_files(outside_directory)




def test_search_text_finds_keyword(tmp_path, monkeypatch):
    test_file = tmp_path / "example.py"
    test_file.write_text(
        "def hello():\n    print('hello world')\n",
        encoding="utf-8"
    )

    monkeypatch.setattr("tools.search.WORKSPACE", tmp_path.resolve())

    results = search_text("hello")

    assert len(results) == 2
    assert results[0]["file_path"] == str(test_file.resolve())
    assert results[0]["line_number"] == 1
    assert results[1]["line_number"] == 2


def test_search_text_no_match(tmp_path, monkeypatch):
    test_file = tmp_path / "example.py"
    test_file.write_text(
        "print('hello world')\n",
        encoding="utf-8"
    )

    monkeypatch.setattr("tools.search.WORKSPACE", tmp_path.resolve())

    results = search_text("execute_tool")

    assert results == []


def test_search_text_multiple_files(tmp_path, monkeypatch):
    file_one = tmp_path / "first.py"
    file_two = tmp_path / "second.py"

    file_one.write_text("execute_tool()\n", encoding="utf-8")
    file_two.write_text("execute_tool('test')\n", encoding="utf-8")

    monkeypatch.setattr("tools.search.WORKSPACE", tmp_path.resolve())

    results = search_text("execute_tool")

    assert len(results) == 2
    assert results[0]["file_path"] == str(file_one.resolve())
    assert results[1]["file_path"] == str(file_two.resolve())


def test_find_symbols_function(tmp_path, monkeypatch):
    test_file = tmp_path / "example.py"
    test_file.write_text(
        "def calculate():\n    pass\n",
        encoding="utf-8"
    )

    monkeypatch.setattr("tools.search.WORKSPACE", tmp_path.resolve())

    results = find_symbols(tmp_path)

    functions = [item for item in results if item["type"] == "function"]

    assert len(functions) == 1
    assert functions[0]["name"] == "calculate"
    assert functions[0]["line_number"] == 1


def test_find_symbols_class(tmp_path, monkeypatch):
    test_file = tmp_path / "example.py"
    test_file.write_text(
        "class Calculator:\n    pass\n",
        encoding="utf-8"
    )

    monkeypatch.setattr("tools.search.WORKSPACE", tmp_path.resolve())

    results = find_symbols(tmp_path)

    classes = [item for item in results if item["type"] == "class"]

    assert len(classes) == 1
    assert classes[0]["name"] == "Calculator"
    assert classes[0]["line_number"] == 1


def test_find_symbols_line_number(tmp_path, monkeypatch):
    test_file = tmp_path / "example.py"
    test_file.write_text(
        "\n\n\ndef calculate():\n    pass\n",
        encoding="utf-8"
    )

    monkeypatch.setattr("tools.search.WORKSPACE", tmp_path.resolve())

    results = find_symbols(tmp_path)

    assert results[0]["name"] == "calculate"
    assert results[0]["line_number"] == 4


def test_find_symbols_nested_method(tmp_path, monkeypatch):
    test_file = tmp_path / "example.py"
    test_file.write_text(
        "class Calculator:\n"
        "    def add(self):\n"
        "        pass\n",
        encoding="utf-8"
    )

    monkeypatch.setattr("tools.search.WORKSPACE", tmp_path.resolve())

    results = find_symbols(tmp_path) 
    names = [item["name"] for item in results]

    assert "Calculator" in names
    assert "add" in names

    
def test_find_symbols_skips_invalid_syntax(tmp_path, monkeypatch):
    broken_file = tmp_path / "broken.py"
    valid_file = tmp_path / "valid.py"

    broken_file.write_text("def broken(\n", encoding="utf-8")
    valid_file.write_text("def calculate():\n    pass\n", encoding="utf-8")

    monkeypatch.setattr("tools.search.WORKSPACE", tmp_path.resolve())

    results = find_symbols(tmp_path)

    names = [item["name"] for item in results]

    assert "calculate" in names
    assert "broken" not in names


def test_read_source_file(tmp_path, monkeypatch):
    from tools import search

    test_file = tmp_path / "sample.py"
    test_file.write_text("line 1\nline 2\nline 3\n", encoding="utf-8")

    monkeypatch.setattr(search, "WORKSPACE", tmp_path)

    result = search.read_source_file(test_file)

    assert result == "line 1\nline 2\nline 3\n"


def test_read_source_file_line_range(tmp_path, monkeypatch):
    from tools import search

    test_file = tmp_path / "sample.py"
    test_file.write_text("line 1\nline 2\nline 3\n", encoding="utf-8")

    monkeypatch.setattr(search, "WORKSPACE", tmp_path)

    result = search.read_source_file(test_file, 2, 3)

    assert result == "line 2\nline 3\n"


def test_read_source_file_within_context_limit(tmp_path, monkeypatch):
    from tools import search

    test_file = tmp_path / "small.py"
    test_file.write_text("print('hello')\n" * 200, encoding="utf-8")
    monkeypatch.setattr(search, "WORKSPACE", tmp_path)

    result = search.read_source_file(test_file)

    assert len(result.splitlines()) == 200


def test_read_source_file_exceeds_full_file_limit(tmp_path, monkeypatch):
    from tools import search

    test_file = tmp_path / "large.py"
    test_file.write_text("print('hello')\n" * 301, encoding="utf-8")
    monkeypatch.setattr(search, "WORKSPACE", tmp_path)

    with pytest.raises(ValueError, match="equested content exceeds maximum context limit"):
        search.read_source_file(test_file)



def test_read_source_file_exceeds_range_limit(tmp_path, monkeypatch):
    from tools import search

    test_file = tmp_path / "large.py"
    test_file.write_text("print('hello')\n" * 301, encoding="utf-8")
    monkeypatch.setattr(search, "WORKSPACE", tmp_path)

    with pytest.raises(ValueError, match="Requested content exceeds maximum context limit"):
        search.read_source_file(test_file, 1, 301)