import time
import logging

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage
from pages.locators import MusafirBookPageLocators


class MusafirBookPageTest(BasePage,MusafirBookPageLocators):

    # def __init__(self, web_driver, wait):
    #     self.driver = web_driver
    #     self.wait = wait

    # # object repository
    # book_button = (By.XPATH,"//button[normalize-space(text())=('Book')]")
    @allure.step(title="step1: click_book")
    def click_book(self):
        logging.info('Inside method: click_book')
        self.click(self.book_button)

    @allure.step(title="step1: heading_check")
    def page_heading(self, expected, replace=False, source=None, destination=None):
        logging.info('Inside method: page_heading (Book Page)')
        # Now self.verify_page_heading resolves to BasePage method
        self.verify_page_heading(self.heading, expected, replace, source, destination)