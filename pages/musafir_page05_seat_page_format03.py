import logging
import time

import allure
from selenium.common import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage
from pages.locators import MusafirSeatPageLocators


class MusafirSeatPageTest(BasePage,MusafirSeatPageLocators):
    # def __init__(self, web_driver, wait):
    #     self.driver = web_driver
    #     self.wait = wait
    @allure.step(title="step1: seat_selection")
    def seat_selection(self):
        # Check if skip button exists
        skip_buttons = self.driver.find_elements(*self.skip_button)
        if skip_buttons:
            logging.info("Clicking skip button for seat selection")
            skip_btn = self.wait_for_element_to_be_clickable(self.skip_button)

            # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", skip_btn)

            # Try clicking safely
            try:
                skip_btn.click()
            except ElementClickInterceptedException:
                logging.warning("Element click intercepted, clicking via JS")
                self.driver.execute_script("arguments[0].click();", skip_btn)

            # Optional: wait for next element after skip
            # self.wait_for_element_to_be_visible(self.next_step_element)




