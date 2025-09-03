import time
import pytest
from Login.test_baseclass import BaseClass
from Login.test_login import Login_page
#from Login.test_loginData import login_data


class Test_login(BaseClass):
    def test_login(self):
        self.driver.implicitly_wait(12)
        log = self.getLogger()
        login = Login_page(self.driver)
        login.signin_button()
        login.put_Email().send_keys("testaccount@yopmail.com")
        log.info("Email entered successfully")
        login.next_button()
        login.put_password().send_keys("helloworld@123")
        login.Login_b()
        login.Business_dropdown()
        login.business_default()
        login.open_sidebar()
        login.click_providers()
        login.search()
        login.Movetoprofile()
        login.click_services()
        login.service_Assignment()