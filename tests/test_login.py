import pytest
from utilities.helper import load_json

test_data=load_json('test-data/test_data.json')
user_creds=test_data['valid_creds']

@pytest.mark.login
@pytest.mark.smoke
def test_login_valid_credentials(login_page,log):
    # Test login with valid credentials
    # login_page.open("https://www.saucedemo.com/")
    login_page.open(test_data["url"])
    # login_page.login('standard_user','secret_sauce')
    # log.info('Url is opened.')
    login_page.login(user_creds['user_name'],user_creds['pass_word'])
    