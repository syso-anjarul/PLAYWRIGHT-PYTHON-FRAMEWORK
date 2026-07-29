"""this is base class which is parent class for all page class and have browser open and 
all playwrite action methods and logger"""

from playwright.sync_api import Page, Expect
from utilities.logging import get_logger
log=get_logger(__name__)
class BasePage(object):
    def __init__(self, page: Page):
        self.page=page

    #to open the browser with url.
    def goto(self,str:str):
        print('Opening: {}'.format(str))
        log.info(f"navigating to the url-{str}")

        self.page.goto(str)