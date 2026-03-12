# Agrupar as configurações de todos os testes
import pytest
from utils.driver_factory import create_driver

# Define um fixture para driver(o teste vai procurar o driver neste arquivo py)
@pytest.fixture
def driver():
    driver = create_driver()
    # Entrega o drive para teste
    yield driver
    driver. quit()
    