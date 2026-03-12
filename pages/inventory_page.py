# Importando class By para interagir com os elementos HTML
from selenium.webdriver.common.by import By

# Representa a página de produtos do site
class InventoryPage: 
    
    # Construtor da classe
    def __init__(self,driver):
        self.driver = driver
        
    add_cart_button= (By.ID,"add-to-cart-sauce-labs-backpack")
    cart_icon=(By.CLASS_NAME,"shopping_cart_link")
    
    # Ações que a página realiza
    
    def add_product_cart(self):
        self.driver.find_element(*self.add_cart_button).click()
        
    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()
    
    
