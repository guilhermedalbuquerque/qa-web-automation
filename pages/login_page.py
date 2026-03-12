# Importando class By para interagir com os elementos HTML
from selenium.webdriver.common.by import By

# Classe representando página do site
class LoginPage:
    
    # Construtor da classe
    def __init__(self,driver):
        self.driver = driver
    
    # Elementos para da página

    username_input= (By.ID,"user-name")
    password_input= (By.ID,"password")
    login_button= (By.ID, "login-button")

    # Ações que a página realiza
    
    def enter_username(self,username):
        self.driver.find_element(*self.username_input).send_keys(username)
        
    def enter_password(self,password):
        self.driver.find_element(*self.password_input).send_keys(password)
        
    def click_login(self):
        self.driver.find_element(*self.login_button).click()
        
    def login (self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        

