from pages.login_page import LoginPage
from pages.inventory_pages import InventoryPage
from pages.cart_page import CartPage

def test_add_to_cart(driver):
    login=LoginPage(driver)
    login.open()
    login.login("standard_user","secret_sauce")
    
    # to add the multiple product 
    inventory=InventoryPage(driver)
    inventory.add_item_to_cart()
    
    assert inventory.get_cart_count() == "1", "Cart count should be 1 after adding one item"    
   
    