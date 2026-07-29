from playwright.sync_api import Page
from pages.BasePage import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @property
    def userName_input(self):
        return self.page.locator('#user-name')
    @property
    def userPass_input(self):
        return self.page.locator('#password')
    @property
    def clickLogin_btn(self):
        return self.page.locator('#login-button')

    def open(self, url):
        self.goto(url)
        return self
    
    def login(self, userName:str, passWord:str):
        self.userName_input.fill(userName)
        self.userPass_input.fill(passWord)
        self.clickLogin_btn.click()