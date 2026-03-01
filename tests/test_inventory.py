def test_products_are_displayed(logged_in_driver, inventory_page):
    """After login, the inventory list contains at least one product."""
    names = inventory_page.get_product_names()
    assert len(names) > 0, "No products found on inventory page"


def test_add_product_to_cart(logged_in_driver, inventory_page):
    """Adding the first product increments the cart badge to 1."""
    inventory_page.add_first_product_to_cart()
    count = inventory_page.get_cart_count()
    assert count == "1", f"Expected cart count '1', got '{count}'"
