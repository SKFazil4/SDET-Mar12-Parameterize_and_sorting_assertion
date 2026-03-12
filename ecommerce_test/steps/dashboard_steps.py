from pytest_bdd import given, when, then, scenarios, parsers
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


@given("User logged in")
def logged_in_page_fixture(page):
    # Use the logged_in_page fixture from conftest.py
    login = LoginPage(page)
    login.goto()
    login.login("test@qabrains.com","Password123")


@when(parsers.parse('User sort products by "{sort_order}"'))
def sort_products(page, sort_order):
    dashboard = DashboardPage(page)
    dashboard.wait_for_products()
    dashboard.sort_products(sort_order)
    # store products locator in context for later verification
    page.products = dashboard.get_products()


@then('products should be displayed from lowest price to highest price')
def verify_low_to_high(page):
    dashboard = DashboardPage(page)
    products = page.products
    prices = dashboard.get_product_prices(products)
    assert prices == sorted(prices), f"Expected prices sorted low->high, got {prices}"


@then('products should be displayed from highest price to lowest price')
def verify_high_to_low(page):
    dashboard = DashboardPage(page)
    products = page.products
    prices = dashboard.get_product_prices(products)
    assert prices == sorted(prices, reverse=True), f"Expected prices sorted high->low, got {prices}"