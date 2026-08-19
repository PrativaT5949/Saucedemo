from pages.login_page import LoginPage
from pages.inventory_pages import InventoryPage

def test_valid_login(driver):
    login=LoginPage(driver)
    login.open()
    login.login("standard_user","secret_sauce")
    
    inventory=InventoryPage(driver)
    
    assert inventory.is_loaded(), "Login failed -product page didnot load"
    
def test_invalid_login(driver):
    login=LoginPage(driver)
    login.open()
    login.login("wrong_user","wrong_password")
    
    error=login.get_error_message()
    
    assert "Username and password do not match" in error, \
        f"Expected error message not shown. Got: {error}"