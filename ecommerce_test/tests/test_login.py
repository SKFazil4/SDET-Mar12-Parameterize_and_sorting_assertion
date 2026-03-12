from pytest_bdd import scenario
from steps.login_steps import *

def test_successful_login(page, login_data):
    email, password = login_data
    page.goto("https://practice.qabrains.com/ecommerce/login")
    page.locator("#email").fill(email)
    page.locator("#password").fill(password)
    page.get_by_role("button", name="Login").click()

# Negative login scenario
@scenario('../features/login.feature', 'Negative login')
def test_negative_login():
    pass