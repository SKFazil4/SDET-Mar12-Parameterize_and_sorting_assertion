from pages.base_page import BasePage
from playwright.sync_api import expect

class DashboardPage(BasePage):

    def wait_for_products(self):
        self.page.locator("div.products").wait_for(state="visible")

    def get_products(self):
        return self.page.locator("div.products > div")

    def get_product_names(self, products):
        return [
            products.nth(i).locator(".text-lg.block.decoration-0.font-semibold.font-oswald.text-gray-900").inner_text()
            for i in range(products.count())
        ]

    def get_product_prices(self, products):
        return [
            float(products.nth(i).locator("span.text-lg.font-bold").inner_text().replace("$", ""))
            for i in range(products.count())
        ]

    def sort_products(self, order: str):
        # order can be: "Low to High (Price)" or "High to Low (Price)"
        self.page.locator("div:has-text('Order by') button[role='combobox']").click()
        self.page.get_by_text(order).click()
        self.page.wait_for_load_state("networkidle")