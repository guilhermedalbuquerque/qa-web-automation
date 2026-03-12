# Importando bibliotecas de Controle e Execução do navegador

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def create_driver():
    
    # Criar drive no chrome
    
    service= Service(ChromeDriverManager().install())
    
    # Iniciar navegador Chrome
    
    driver = webdriver.Chrome(service=service)
    
    # Colocar em tela cheia
    driver.maximize_window()
    
    return driver