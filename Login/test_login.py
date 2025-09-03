import time
import pytest
from selenium.common import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class Login_page:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.actions = ActionChains(self.driver)

    signup_button = (By.XPATH, "//button[normalize-space()='Signup']")
    putEmail = (By.ID, "email")
    nextBtn = (By.XPATH, "//button[contains(text(),'Next')]")
    password = (By.XPATH, "//*[@id='password']")
    login_button = (By.XPATH, "//button[normalize-space()='Login']")
    Business_selection = (By.XPATH, "//span[text()='Owner']")
    default_business = (By.XPATH, "//div[text()='Set as Default']")
    search_business = (By.XPATH, "//input[@placeholder='Enter Business Name']")
    sidebar = (By.CSS_SELECTOR, "div.AppLayout_sidebar__MzWFO")
    providers = (By.XPATH, "//div[normalize-space()='Providers']")
    search_input = (By.XPATH, "//input[@placeholder='Search']")
    more_icon = (By.XPATH, "//img[contains(@src,'more-v-black')]")
    profile_item = (By.XPATH, "//li[@role='menuitem']//div[normalize-space(text())='Profile']")
    services = (By.XPATH, "//div[@class='cursor-pointer px-1 mx-1']")
    unassigned = (By.XPATH, "//p[@class='mb-0' and text()='Unassigned']")
    plus = (By.CSS_SELECTOR, "body > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(3) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > din:nth-child(1) > div:nth-child(1) > div:nth-child(3) > label:nth-child(1) > label:nth-child(2) > div:nth-child(1)")
    checkbox = (By.XPATH, "//div[contains(@class,'d-flex align-items-center justify-content-between p-3 pt-0')]//input[contains(@type,'checkbox')]")
    saveButton = (By.XPATH, "//button[normalize-space()='Save']")

    def signin_button(self):
        element = self.wait.until(EC.element_to_be_clickable(Login_page.signup_button))
        element.click()
        return element

    def put_Email(self):
        element = self.wait.until(EC.visibility_of_element_located(Login_page.putEmail))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element

    def next_button(self):
        time.sleep(1)
        element = self.wait.until(EC.element_to_be_clickable(Login_page.nextBtn))
        element.click()
        return element

    def put_password(self):
        return self.wait.until(EC.visibility_of_element_located(Login_page.password))

    def Login_b(self):
        element = self.wait.until(EC.element_to_be_clickable(Login_page.login_button))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()
        return element

    def Business_dropdown(self):
        element = self.wait.until(EC.element_to_be_clickable(Login_page.Business_selection))
        element.click()
        searchB = self.wait.until(EC.element_to_be_clickable(Login_page.search_business))
        searchB.send_keys("service assignment")
        return searchB

    def business_default(self):
        element = self.wait.until(EC.element_to_be_clickable(Login_page.default_business))
        element.click()
        return element

    def open_sidebar(self):
        sidebar_element = self.wait.until(EC.presence_of_element_located(Login_page.sidebar))
        self.actions.move_to_element(sidebar_element).perform()

    def click_providers(self):
        self.open_sidebar()
        provider = self.wait.until(EC.element_to_be_clickable(Login_page.providers))
        provider.click()
        return provider

    def search(self):
        element = self.wait.until(EC.element_to_be_clickable(Login_page.search_input))
        element.send_keys("double@yopmail.com")
        option = self.wait.until(EC.element_to_be_clickable(Login_page.more_icon))
        time.sleep(2)
        option.click()
        return option

    def Movetoprofile(self):
        element = self.wait.until(EC.element_to_be_clickable(Login_page.profile_item))
        element.click()
        return element

    def click_services(self):
        time.sleep(1)
        element = self.wait.until(EC.element_to_be_clickable(Login_page.services))
        element.click()
        return element

    def service_Assignment(self):
        filter_element = self.wait.until(EC.element_to_be_clickable(Login_page.unassigned))
        filter_element.click()

        while True:
            try:
                plus_button = self.wait.until(EC.element_to_be_clickable(Login_page.plus))
                plus_button.click()

                try:
                    check_all = self.wait.until(EC.element_to_be_clickable(Login_page.checkbox))
                    check_all.click()
                    print("Checkbox clicked.")
                except TimeoutException:
                    print("No checkbox found, moving to Save.")

                save = self.wait.until(EC.element_to_be_clickable(Login_page.saveButton))
                save.click()
                time.sleep(1)
                print("Save clicked.")

            except TimeoutException:
                print("No more plus buttons available.")
                break

        return True
