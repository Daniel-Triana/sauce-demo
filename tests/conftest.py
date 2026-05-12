import os

import pytest
from playwright.sync_api import Page

from utils.json_utils import read_json_file

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_LOGIN_USERS_PATH = os.path.join(_REPO_ROOT, "test_data", "login_users.json")


@pytest.fixture(scope="session")
def user_data():
    return read_json_file(_LOGIN_USERS_PATH)


@pytest.fixture(autouse=True)
def before_each_after_each(page: Page):
    page.goto("/")
    yield

