import logging

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage
from pages.locators import MusafirPaymentPageLocators


class MusafirPaymentPageTest(BasePage,MusafirPaymentPageLocators):

    # def __init__(self, web_driver, wait):
    #     self.driver = web_driver
    #     self.wait = wait


    @allure.step(title="step1: switch_to_payment_frame")
    def switch_to_payment_frame(self):
        logging.info("Switching to payment iframe")
        self.switch_to_frame(self.payment_frame)

    @allure.step(title="step2: fill_card_num")
    def fill_card_num(self, num):
        logging.info("Inside method: fill_card_num")
        self.enter_text(self.card_num, num)

    @allure.step(title="step3: fill_name_on_card")
    def fill_name_on_card(self, name):
        logging.info("Inside method: fill_name_on_card")
        self.enter_text(self.name_on_card, name)

    @allure.step(title="step4: fill_month")
    def fill_month(self, option):
        logging.info("Inside method: fill_month")
        self.select_by_value(self.month_dd, option)

    @allure.step(title="step5: fill_year")
    def fill_year(self, option):
        logging.info("Inside method: fill_year")
        self.select_by_value(self.year_dd, option)

    @allure.step(title="step6: fill_security_code")
    def fill_security_code(self, code):
        logging.info("Inside method: fill_security_code")
        self.enter_text(self.security_code, code)

    @allure.step(title="step7: click payment_button")
    def payment_button(self):
        logging.info("Inside method: payment_button")
        self.click(self.pay_button)