import hashlib

from playwright.sync_api import Page, expect

from pages.inventoryPage import InventoryPage
from pages.loginPage import LoginPage


def hash_bytes(byte_data):
    return hashlib.sha256(byte_data).hexdigest()


def test_product_images_are_unique_by_content(page: Page, user_data):
    problem_user = user_data["problem_user"]
    login_page = LoginPage(page)
    login_page.login(problem_user["username"], problem_user["password"])
    inventory_page = InventoryPage(page)
    expect(inventory_page.inventory_img_list).to_have_count(6)
    image_elements = inventory_page.inventory_img_list
    count = image_elements.count()
    image_hashes = []
    for i in range(count):
        src = image_elements.nth(i).get_attribute("src")
        image_bytes = page.evaluate(
            """async (src) => {
                const res = await fetch(src);
                const buffer = await res.arrayBuffer();
                return Array.from(new Uint8Array(buffer));
            }""",
            src,
        )
        byte_data = bytes(image_bytes)
        image_hashes.append(hash_bytes(byte_data))

    unique_hashes = set(image_hashes)
    assert len(image_hashes) != len(unique_hashes), (
        f"Duplicate images were found by content: {len(image_hashes) - len(unique_hashes)}"
    )

