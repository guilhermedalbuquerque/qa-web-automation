# Importando classe  para textar preenchimento do site (função de criação de drive já está no "conftest.py")
from utils.driver_factory import create_driver
from pages.login_page import LoginPage
import time

# Função para testar login na página
def test_login_success(driver):
    
    driver.get("https://www.saucedemo.com")
    login_page = LoginPage(driver)
    
    login_page.login("standard_user", "secret_sauce")
    
    time.sleep(5)
    
    