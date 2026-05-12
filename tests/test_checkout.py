from playwright.sync_api import Page, expect

from pages.cartPage import CartPage
from pages.checkoutPage import CheckoutPage
from pages.inventoryPage import InventoryPage
from pages.loginPage import LoginPage


def test_checkout_happy_path(page: Page, user_data):
    valid = user_data["valid_user"]
    login_page = LoginPage(page)
    login_page.login(valid["username"], valid["password"])

    inventory_page = InventoryPage(page)
    expect(inventory_page.inventory_container).to_be_visible()
    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()

    cart_page = CartPage(page)
    expect(cart_page.cart_list).to_be_visible()
    cart_page.checkout()

    checkout_page = CheckoutPage(page)
    checkout_page.fill_checkout_step_one("Ada", "Lovelace", "12345")
    checkout_page.continue_from_step_one()
    checkout_page.finish_order()

    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")
