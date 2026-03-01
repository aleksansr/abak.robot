from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"

    PRODUCT_LIST = (By.CLASS_NAME, "inventory_list")
    PRODUCT_TITLES = (By.CLASS_NAME, "inventory_item_name")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button[data-test^='add-to-cart']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def get_product_names(self):
        items = self.find_all(self.PRODUCT_TITLES)
        return [item.text for item in items]

    def add_first_product_to_cart(self):
        buttons = self.find_all(self.ADD_TO_CART_BUTTONS)
        if buttons:
            buttons[0].click()

    def get_cart_count(self):
        return self.get_text(self.CART_BADGE)
