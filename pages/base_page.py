import datetime
import logging
import time

import allure
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

from pages import locators
from pages.locators import GlobalLocators


class BasePage(GlobalLocators):
    def __init__(self, web_driver):
        self.driver = web_driver.driver
        self.wait = web_driver.wait

    def wait_for_element_to_be_clickable(self, locator):
        return self.wait.until(ec.element_to_be_clickable(locator))

    def wait_for_element_to_be_visible(self, locator):
        return self.wait.until(ec.visibility_of_element_located(locator))

    def wait_for_all_elements_to_be_visible(self, locator):
        return self.wait.until(ec.presence_of_all_elements_located(locator))

    def click(self, locator):
        element = self.wait_for_element_to_be_clickable(locator)
        element.click()

    def select_by_value(self, locator, option):
        select = Select(self.wait_for_element_to_be_visible(locator))
        select.select_by_value(option)

    def select_by_text(self, locator, option):
        select = Select(self.wait_for_element_to_be_visible(locator))
        select.select_by_visible_text(option)

    def select_by_index(self, locator, option):
        select = Select(self.wait_for_element_to_be_visible(locator))
        select.select_by_index(option)

    def enter_text(self, locator, value):
        self.wait_for_element_to_be_visible(locator).send_keys(value)

    def get_text(self, locator):
        return self.wait_for_element_to_be_visible(locator).text
    # def screenshot_allure(self):
    #     current_time = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    #     screenshot_filename = f"screenshot_{current_time}.png"
    #     allure.attach(self.driver.get_screenshot_as_png(), name=screenshot_filename, attachment_type=AttachmentType.PNG)

    # def take_screenshot(self, file_name):
    #     self.driver.save_screenshot(file_name)

    def find_available_dates(self):
        available_dates = self.wait_for_all_elements_to_be_visible(self.AVAILABLE_DATES)
        # If not enough dates found, go to next month
        if len(available_dates) < 3:
            self.click(self.NEXT_MONTH)
            time.sleep(0.5)
            available_dates = self.wait_for_all_elements_to_be_visible(self.AVAILABLE_DATES)
        return available_dates

    def switch_to_frame(self, locator):
        """
        Wait until the iframe is available and switch to it
        :param locator: tuple (By.ID, 'iframe_id') or (By.XPATH, '//iframe')
        """
        self.wait.until(ec.frame_to_be_available_and_switch_to_it(locator))

    def verify_page_title(self, expected, replace=False, source=None, destination=None):
        logging.info('verify page title')
        if replace:
            expected = expected % (source, destination)
        self.wait_for_page_title(expected)
        assert self.driver.title == expected

    def verify_page_heading(self, locator, expected, replace=False, source=None, destination=None):
        logging.info('verify page heading')

        if replace:
            expected = expected % (source, destination)

        header = self.driver.find_element(*locator)
        assert header.text == expected

    def get_city_name(self, value):
        city, code = value.split(",")
        return city

    def wait_for_page_title(self, expected_title, timeout=30):
        WebDriverWait(self.driver, timeout).until(ec.title_contains(expected_title))

    def screenshot_allure(self):
        current_time = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        screenshot_filename = f"screenshot_{current_time}.png"
        allure.attach(self.driver.get_screenshot_as_png(), name=screenshot_filename, attachment_type=AttachmentType.PNG)

    def take_screenshot(self, file_name):
        self.driver.save_screenshot(file_name)