# bibliotecas para teste de tempo de abertura e fechamento do site (função de criação de drive já está no "conftest.py")
from utils.driver_factory import create_driver
import time

def test_open_site_demo(driver):
    
    # chamada da função de criação de navegador
    
    
    # solicitação para retorno do site
    driver.get("https://www.saucedemo.com")
    
    # tempo de espera até fechamento do site
    time.sleep(5)
    
    #fechar site
    
