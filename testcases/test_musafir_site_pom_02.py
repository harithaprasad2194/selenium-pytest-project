import logging
import time

import allure


from pages.musafir_page01_home_page_format02 import MusafirHomePageTest
from utils.base_class import BaseClass
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

@allure.story("Validating flight booking scenario format 02")
def test_musafir_site_format_02(init_driver):
    logging.info("Inside method test_musafir_site_format_02")
    # hp = MusafirHomePageTest(init_driver.driver, init_driver.wait)
    hp = MusafirHomePageTest(init_driver)
    hp.click_flights_tab()
    hp.fill_from_city("Kochi, India (COK)")
    hp.fill_to_city("Thiruvananthapuram, India (TRV)")
    hp.enter_start_date()
    hp.enter_end_date()
    hp.select_no_of_adults("1")
    hp.select_no_of_children(0)
    hp.select_no_of_infants("0 infants")
    hp.click_find_flights()
    time.sleep(20)






