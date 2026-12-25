import sys


def test_python_version_meets_project_minimum():
    assert sys.version_info >= (3, 12)
