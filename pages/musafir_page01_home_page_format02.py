import logging

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.select import Select

from pages.base_page import BasePage


class MusafirHomePageTest(BasePage):

    # def __init__(self, web_driver, wait):
    #     self.driver = web_driver
    #     self.wait = wait

    # object repository
    flights_tab  = (By.XPATH,"//label[normalize-space (text())=('Flights')]")
    from_city = (By.XPATH,"//input[@name='Origin'] ")
    to_city = (By.XPATH,"//input[@name='Destination']")
    leave_on = (By.XPATH,"//input[@name='StartDate']")
    leave_on_date = (By.XPATH, "//li[@date='2026-02-26']")
    return_on = (By.XPATH,"//input[@name='EndDate']")
    return_on_date = (By.XPATH, "//li[@date='2026-02-27']")
    adults_dd = (By.XPATH,"//select[@name='AdultsFlight']")
    children_dd = (By.XPATH,"//select[@name='ChildrenFlight']")
    infants_dd = (By.XPATH,"//select[@name='InfantsFlight']")
    find_flights = (By.XPATH, "//i[normalize-space (text())=('Find flights')]")

    @allure.step(title="step1: click flights tab")
    def click_flights_tab(self):
        logging.info('Inside method: click_flights_tab')
        # self.driver.find_element(*self.flights_tab).click()
        self.click(self.flights_tab)

    @allure.step(title="step2: fill from city")
    def fill_from_city(self, city):
        logging.info('Inside method: fill_from_city')
        # self.driver.find_element(*self.from_city).send_keys(city)
        self.enter_text(self.from_city, city)

    @allure.step(title="step3: fill to city")
    def fill_to_city(self, city):
        logging.info('Inside method: fill_to_city')
        # self.driver.find_element(*self.to_city).send_keys(city)
        self.enter_text(self.to_city, city)

    @allure.step(title="step4: enter start date")
    def enter_start_date(self):
        logging.info('Inside method: enter_start_date')
        # self.driver.find_element(*self.leave_on).click()
        self.click(self.leave_on)
        # start_date = self.wait.until(ec.visibility_of_element_located(self.leave_on_date))
        # start_date.click()
        self.click(self.leave_on_date)

    @allure.step(title="step5: enter end date")
    def enter_end_date(self):
        logging.info('Inside method: enter_end_date')
        # self.driver.find_element(*self.return_on).click()
        self.click(self.return_on)
        # end_date = self.wait.until(ec.visibility_of_element_located(self.return_on_date))
        # end_date.click()
        self.click(self.return_on_date)

    @allure.step(title="step6: select no of adults")
    def select_no_of_adults(self, option):
        logging.info('Inside method: select_no_of_adults')
        # adults = Select(self.driver.find_element(*self.adults_dd))
        # adults.select_by_value(option)
        self.select_by_value(self.adults_dd, option)

    @allure.step(title="step7: select no of children")
    def select_no_of_children(self, option):
        logging.info('Inside method: select_no_of_children')
        # child = Select(self.driver.find_element(*self.children_dd))
        # child.select_by_index(option)
        self.select_by_index(self.children_dd, option)

    @allure.step(title="step8: select no of infants")
    def select_no_of_infants(self, option):
        logging.info('Inside method: select_no_of_infants')
        # infant = Select(self.driver.find_element(*self.infants_dd))
        # infant.select_by_visible_text(option)
        self.select_by_text(self.infants_dd, option)


    @allure.step(title="step9: click find flights")
    def click_find_flights(self):
        logging.info('Inside method: click_find_flights')
        # find_flights = self.driver.find_element(*self.find_flights)
        # find_flights.click()
        self.click(self.find_flights)















