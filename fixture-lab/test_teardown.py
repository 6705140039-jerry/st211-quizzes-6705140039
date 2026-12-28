import os
import pytest


@pytest.fixture
def temp_file():
    filename = "test_data.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write("test content")
    print("\n[setup] file created")

    yield filename

    if os.path.exists(filename):
        os.remove(filename)
    print("\n[teardown] file removed")


def test_file_exists(temp_file):
    assert os.path.exists(temp_file)


def test_file_content(temp_file):
    with open(temp_file, encoding="utf-8") as file:
        assert file.read() == "test content"
