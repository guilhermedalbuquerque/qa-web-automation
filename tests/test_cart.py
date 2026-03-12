# Importando classes  para logar no site e testar o carrinho de compra (função de criação de drive já está no "conftest.py")
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_add_product(driver):
    
    
    
    driver.get("https://www.saucedemo.com")
    login_page= LoginPage(driver)
    login_page.login("standard_user","secret_sauce")
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_cart()
    inventory_page.open_cart()
    
    # Confere se estamos na página do carrinho pela palavra na URL
    
    assert "cart" in driver.current_url
    
    
    
    
    
 