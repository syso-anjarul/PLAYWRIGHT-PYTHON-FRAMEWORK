import pytest
from playwright.sync_api import sync_playwright,Playwright
from pages.Login_Page import LoginPage
from utilities.logging import get_logger
log=get_logger(__name__)


def pytest_addoption(parser):
    parser.addoption(
        '--browsers',
        action='store',
        default="chromium",
        choices=['chromium', 'firefox','webkit'],
        help='browser name'
    )
#this run all Tcs in all browsers
# @pytest.fixture(scope='function',params=['chromium','firefox','webkit'])

@pytest.fixture(scope='function')
def page(request):
    #this browserName for parallel cross browser execution.
    # browser_name=request.param

    # this browser name is for single execution.
    browser_name=request.config.getoption('--browsers')
    with sync_playwright() as p:
        # browser=p.chromium.launch(headless=False)
        # this browser is for parallel browser execution.
        # browser=getattr(p, browser_name).launch(headless=False,args=["--start-maximized"])

        #browser for cross browser execution
        if browser_name=='chromium':
            browser=p.chromium.launch(
                    headless=False, 
                    args=["--start-maximized"],

                )

        elif browser_name=='firefox':
            browser=p.firefox.launch(headless=False, args=["--start-maximized"])

        context=browser.new_context(no_viewport=True)
        # page=browser.new_page()
        page=context.new_page()
        yield page
        #cookies
        cookies=context.cookies()
        print(f'***cookies*****{cookies}')
        browser.close()

"""
fixture to deploy page class directly in the test class.
"""
@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture 
def log():
    return log