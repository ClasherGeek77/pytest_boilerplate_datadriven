import os

_project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# dynamic, changes between runs or environments
environment_data = {
    # the local reqresin clone, ../reqresin_clone/server.py, see README
    "base_url": os.environ.get("BASE_URL", "http://localhost:40000"),
    "timeout": int(os.environ.get("API_TIMEOUT", "10")),  # seconds per request
    # where the clone lives, only needed when BASE_URL answers nothing
    "clone_dir": os.path.abspath(
        os.environ.get("REQRESIN_CLONE_DIR", os.path.join(_project_dir, "..", "reqresin_clone"))
    ),
}
