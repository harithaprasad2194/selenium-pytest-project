from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.select import Select


class MusafirHomePageTest:

    def __init__(self, web_driver, wait):
        self.driver = web_driver
        self.wait = wait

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

    def click_flights_tab(self):
        self.driver.find_element(*self.flights_tab).click()

    def fill_from_city(self, city):
        self.driver.find_element(*self.from_city).send_keys(city)

    def fill_to_city(self, city):
        self.driver.find_element(*self.to_city).send_keys(city)

    def enter_start_date(self):
        self.driver.find_element(*self.leave_on).click()
        start_date = self.wait.until(ec.visibility_of_element_located(self.leave_on_date))
        start_date.click()

    def enter_end_date(self):
        self.driver.find_element(*self.return_on).click()
        end_date = self.wait.until(ec.visibility_of_element_located(self.return_on_date))
        end_date.click()

    def select_no_of_adults(self, option):
        adults = Select(self.driver.find_element(*self.adults_dd))
        adults.select_by_value(option)

    def select_no_of_children(self, option):
        child = Select(self.driver.find_element(*self.children_dd))
        child.select_by_index(option)

    def select_no_of_infants(self, option):
        infant = Select(self.driver.find_element(*self.infants_dd))
        infant.select_by_visible_text(option)

    def click_find_flights(self):
        find_flights = self.driver.find_element(*self.find_flights)
        find_flights.click()














