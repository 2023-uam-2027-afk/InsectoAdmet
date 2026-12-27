
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_project_has_required_folders():
    required_folders = [
        "backend",
        "frontend",
        "insectoadmet",
        "targets",
        "notebooks",
        "tests",
        "docs",
    ]

    for folder in required_folders:
        assert (PROJECT_ROOT / folder).is_dir()


def test_environment_file_exists():
    assert (PROJECT_ROOT / "environment.yml").is_file()


def test_streamlit_app_exists():
    assert (PROJECT_ROOT / "app.py").is_file()
