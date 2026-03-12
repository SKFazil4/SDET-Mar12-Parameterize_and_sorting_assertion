import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def context(browser):
    context = browser.new_context()
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    yield page

@pytest.fixture(params=[
    ("test@qabrains.com", "Password123"),
    ("practice@qabrains.com", "Password123"),
    ("student@qabrains.com", "Password123")
])
def login_data(request):
    return request.param

@pytest.fixture
def logged_in_page(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("test@qabrains.com", "Password123")
    return page