from playwright.sync_api import Page, expect

from pages.inventoryPage import InventoryPage
from pages.loginPage import LoginPage


def test_successful_login(page: Page, user_data):
    valid_user = user_data["valid_user"]
    login_page = LoginPage(page)
    login_page.login(valid_user["username"], valid_user["password"])
    inventory_page = InventoryPage(page)
    expect(inventory_page.inventory_container).to_be_visible()


def test_unsuccessful_login(page: Page, user_data):
    locked_user = user_data["locked_user"]
    login_page = LoginPage(page)
    login_page.login(locked_user["username"], locked_user["password"])
    expect(login_page.warning_message).to_have_text(
        "Epic sadface: Sorry, this user has been locked out."
    )

