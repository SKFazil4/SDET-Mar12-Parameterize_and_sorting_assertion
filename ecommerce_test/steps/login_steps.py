from pytest_bdd import given, when, then, scenarios, parsers
from pages.login_page import LoginPage

# register feature file
scenarios('../features/login.feature')


@given("User open the login page")
def open_login(page):
    LoginPage(page).goto()


@when(parsers.parse('User login with "{email}" and "{password}"'))
def login(page, email, password):
    LoginPage(page).login(email, password)


@then("User should see login error messages")
def verify_login_errors(page):
    login_page = LoginPage(page)
    errors = login_page.get_error_messages()
    assert "Username is incorrect." in errors[0]
    assert "Password is incorrect." in errors[1]