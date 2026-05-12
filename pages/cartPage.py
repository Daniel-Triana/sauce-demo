class CartPage:

    def __init__(self, page):
        self.page = page
        self.cart_list = page.locator(".cart_list")
        self.checkout_button = page.locator('[data-test="checkout"]')

    def checkout(self):
        self.checkout_button.click()
