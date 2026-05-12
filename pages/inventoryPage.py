class InventoryPage:

    def __init__(self, page):
        self.page = page
        self.inventory_container = page.locator(".inventory_container")
        self.inventory_img_list = page.locator(".inventory_list img")
        self.add_to_cart_backpack = page.locator(
            '[data-test="add-to-cart-sauce-labs-backpack"]'
        )
        self.shopping_cart_link = page.locator(".shopping_cart_link")

    def add_backpack_to_cart(self):
        self.add_to_cart_backpack.click()

    def open_cart(self):
        self.shopping_cart_link.click()
