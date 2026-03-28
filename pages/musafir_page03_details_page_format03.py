import time
import logging

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage
from pages.locators import MusafirDetailsPageLocators


class MusafirDetailPageTest(BasePage,MusafirDetailsPageLocators):

    # def __init__(self, web_driver, wait):
    #     self.driver = web_driver
    #     self.wait = wait

    @allure.step(title="step1: select_title")
    def select_title(self, value):
        logging.info('Inside method: select_title')
        self.select_by_value(self.title_dropdown, value)

    @allure.step(title="step2: fill_first_name")
    def fill_first_name(self, firstname):
        logging.info("Inside method: fill_first_name")
        self.enter_text(self.first_name, firstname)

    @allure.step(title="step3: fill_last_name")
    def fill_middle_name(self, middle_name):
        logging.info("Inside method: fill_middle_name")
        self.enter_text(self.middle_name, middle_name)

    @allure.step(title="step4: fill_address")
    def fill_last_name(self, lastname):
        logging.info("Inside method: fill_last_name")
        self.enter_text(self.last_name, lastname)

    @allure.step(title="step5: fill_address")
    def enter_email_id(self, email):
        logging.info("Inside method: enter_email_id")
        self.enter_text(self.email_id, email)

    @allure.step(title="step6: enter_phone_no")
    def enter_phone_num(self, num):
        logging.info("Inside method: enter_phone_num")
        self.enter_text(self.phone_no, num)

    @allure.step(title="step7: click_continue_button")
    def click_continue_button(self):
        logging.info("Inside method: click_continue_button")
        self.click(self.continue_btn)






