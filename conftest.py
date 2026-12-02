"""Fixtures every test shares. A test asks for them by name and never imports them:
  api         the clients of the service: api.users_client, api.auth_client
  assertion   the one place with a bare `assert`; every check is logged with a label
Tables of rows (the data-driven tests) are asked for the same way: a test that has an argument named like a key of
TABLES (lib/tables.py) runs once per row of that table, and its pytest id is the row's `id`."""

import logging
import os
import subprocess  # nosec B404
import sys
import time
from urllib.parse import urlparse

import pytest
import requests

from lib.api.clients import AuthClient, UsersClient
from lib.assertion import Assertion
from lib.constants import environment_data
from lib.tables import TABLES, row_ids

logger = logging.getLogger(__name__)


class ApiClient:
    def __init__(self):
        self.users_client = UsersClient()
        self.auth_client = AuthClient()


def clone_is_up():
    try:
        requests.get(environment_data["base_url"] + "/api", timeout=2)
        return True
    except requests.RequestException:
        return False


# the reqresin clone normally runs on its own (see README), but when nothing answers the session starts it from
# REQRESIN_CLONE_DIR and stops it again
@pytest.fixture(autouse=True, scope="session")
def reqres_clone():
    if clone_is_up():
        logger.info(f"reqresin clone is answering on {environment_data['base_url']}")
        yield
        return
    clone_dir = environment_data["clone_dir"]
    if not os.path.isdir(clone_dir):
        raise RuntimeError(
            f"nothing on {environment_data['base_url']} and no clone at {clone_dir}, "
            "start the server or fix REQRESIN_CLONE_DIR in test.env"
        )
    port = urlparse(environment_data["base_url"]).port or 40000
    logger.info(f"starting the reqresin clone from {clone_dir} on port {port}")
    # one local dev server with fixed arguments, nothing from user input
    # the process must outlive this line, the yield and terminate end it
    process = subprocess.Popen(  # pylint: disable=consider-using-with  # nosec B603
        [sys.executable, "server.py", "--port", str(port)],
        cwd=clone_dir,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.STDOUT,
    )
    deadline = time.time() + 15
    while time.time() < deadline and not clone_is_up():
        time.sleep(0.3)
    if not clone_is_up():
        process.terminate()
        raise RuntimeError("the reqresin clone did not answer within 15 seconds")
    yield
    process.terminate()
    process.wait(timeout=10)


@pytest.fixture
def api():
    return ApiClient()


@pytest.fixture
def assertion():
    return Assertion()


# the data-driven hook: every table whose name is an argument of the test becomes one run per row
def pytest_generate_tests(metafunc):
    for argument_name, rows in TABLES.items():
        if argument_name in metafunc.fixturenames:
            metafunc.parametrize(argument_name, rows, ids=row_ids(rows))
