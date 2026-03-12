from pages.base_page import BasePage

class LoginPage(BasePage):
    URL = "https://practice.qabrains.com/ecommerce/login"

    def goto(self):
        self.navigate(self.URL)

    def login(self, email: str, password: str):
        self.fill("#email", email)
        self.fill("#password", password)
        self.page.get_by_role("button", name="Login").click()

    def get_error_messages(self):
        return [
            self.get_text("text=Username is incorrect."),
            self.get_text("text=Password is incorrect.")
        ]