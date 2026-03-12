# QA Web Automation Project

Projeto de automação de testes web utilizando Selenium, Pytest e Python.

## Tecnologias utilizadas

- Python
- Selenium
- Pytest
- Pytest-html

## Estrutura do projeto

qa-web-automation
│
├── pages
│   ├── login_page.py
│   └── inventory_page.py
│
├── tests
│   ├── test_open_site.py
│   ├── test_login.py
│   └── test_cart.py
│
├── utils
│   └── driver_factory.py
│
├── conftest.py
├── READ.md
└── requirements.txt


## Padrão  utilizado para o projeto

Page Object Model (POM)

Esse padrão separa:

- lógica da página
- lógica do teste

Tornando o projeto mais escalável e organizado, com os testes consultando as classe e funções criadas nas páginas.

## Como instalar

Clone o repositório:

git clone https://github.com/guilhermedalbuquerque/qa-web-automation.git

Entre na pasta:

cd qa-web-automation

Crie o ambiente virtual:

python -m venv venv

Ative o ambiente:

Windows:
venv\Scripts\activate

Instale dependências:

pip install -r requirements.txt

## Executar os testes

pytest

## Gerar relatório de execução

pytest --html=report.html

Após a execução será gerado:

report.html