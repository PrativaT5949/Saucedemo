from pages.login_page import LoginPage
from pages.inventory_pages import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


# TC-004 : Login → Add product → Checkout → Verify order complete
def test_checkout(driver):
    # Step 1 — Login
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    # Step 2 — Add first product to cart
    inventory = InventoryPage(driver)
    inventory.add_item_to_cart()
    inventory.go_to_cart()

    # Step 3 — Click Checkout
    cart = CartPage(driver)
    cart.checkout()

    # Step 4 — Fill customer information
    checkout = CheckoutPage(driver)
    checkout.fill_info("Prativa", "Thapa", "44600")
    checkout.click_continue()

    # Step 5 — Finish the order
    checkout.click_finish()

    # Step 6 — Verify order confirmation message
    message = checkout.get_confirmation_message()
    assert "Thank you" in message, \
        f"Order confirmation not shown. Got: {message}"