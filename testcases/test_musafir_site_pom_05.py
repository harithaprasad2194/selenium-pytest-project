import logging
import time

import allure
import pytest


from pages.musafir_page01_home_page_format03 import MusafirHomePageTest
from pages.musafir_page02_book_page_format03 import MusafirBookPageTest
from pages.musafir_page03_details_page_format03 import MusafirDetailPageTest
from pages.musafir_page04_payment_page_format03 import MusafirPaymentPageTest
from pages.musafir_page05_seat_page_format03 import MusafirSeatPageTest
from utils.base_class import BaseClass
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
test_data = [("Kochi, India (COK)","Thiruvananthapuram, India (TRV)")]
@pytest.mark.smoke
@pytest.mark.parametrize("source,destination",test_data)
@allure.story("Validating flight booking scenario format 02")
def test_musafir_site_format_04(pages,source,destination):
    logging.info("Inside method test_musafir_site_format_02")
    # hp = MusafirHomePageTest(init_driver.driver, init_driver.wait)
    # hp = MusafirHomePageTest(init_driver)

    hp = pages["home_page"]
    bp = pages["book_page"]
    dp = pages["detail_page"]
    sp = pages["seat_page"]
    pp = pages["payment_page"]

    hp.click_flights_tab()
    hp.fill_from_city(source)
    hp.fill_to_city(destination)
    hp.enter_start_date()
    hp.enter_end_date()
    hp.select_no_of_adults("1")
    hp.select_no_of_children(0)
    hp.select_no_of_infants("0 infants")
    hp.click_find_flights()
    time.sleep(5)

    # bp = MusafirBookPageTest(init_driver)
    bp.click_book()

    # dp = MusafirDetailPageTest(init_driver)
    dp.select_title("1")
    dp.fill_first_name("Test")
    dp.fill_middle_name("testing")
    dp.fill_last_name("selenium")
    dp.enter_email_id("test@gmail.com")
    dp.enter_phone_num("7865456789")
    dp.click_continue_button()
    time.sleep(5)

    # sp = MusafirSeatPageTest(init_driver)
    sp.seat_selection()



    # pp = MusafirPaymentPageTest(init_driver)
    pp.switch_to_payment_frame()
    pp.fill_card_num("7895694789652845")
    pp.fill_name_on_card("harithatest")
    pp.fill_month("01")
    pp.fill_year("2027")
    pp.fill_security_code("345")
    pp.payment_button()
    time.sleep(10)






