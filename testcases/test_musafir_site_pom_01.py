import time
from pages.musafir_page01_home_page_format01 import MusafirHomePageTest
from utils.base_class import BaseClass


def test_musafir_site_format_01(init_driver):
    hp = MusafirHomePageTest(init_driver.driver, init_driver.wait)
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






