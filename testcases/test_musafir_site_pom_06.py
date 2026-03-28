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
# test_data = [("Kochi, India (COK)","Thiruvananthapuram, India (TRV)")]
@pytest.mark.regression

# @pytest.mark.parametrize("source,destination",test_data)
@allure.story("Validating flight booking scenario format 06")
def test_musafir_site_format_06(pages, test_data):
    logging.info("Inside method test_musafir_site_format_06")
    # hp = MusafirHomePageTest(init_driver.driver, init_driver.wait)
    # hp = MusafirHomePageTest(init_driver)

    hp = pages["home_page"]
    bp = pages["book_page"]
    dp = pages["detail_page"]
    sp = pages["seat_page"]
    pp = pages["payment_page"]
    input_data, ui_data = test_data
    hp.verify_page_title(ui_data["home_page_title"])
    hp.click_flights_tab()
    source = input_data["source"]
    destination = input_data["destination"]
    hp.fill_from_city(source)
    hp.fill_to_city(destination)
    hp.enter_start_date()
    hp.enter_end_date()
    hp.select_no_of_adults("1")
    hp.select_no_of_children(0)
    hp.select_no_of_infants("0 infants")
    hp.screenshot_allure()
    hp.click_find_flights()
    time.sleep(5)
    source_city = hp.get_city_name(source)
    dest_city = hp.get_city_name(destination)

    bp.verify_page_title(ui_data["book_page_title"], True, source_city, dest_city)
    bp.page_heading(ui_data["book_page_header"], True, source_city, dest_city)




    # bp = MusafirBookPageTest(init_driver)
    bp.click_book()

    # dp = MusafirDetailPageTest(init_driver)
    dp.select_title("1")
    dp.fill_first_name(input_data["first_name"])
    dp.fill_middle_name(input_data["mid_name"])
    dp.fill_last_name(input_data["last_name"])
    dp.enter_email_id(input_data["email_id"])
    dp.enter_phone_num(input_data["phone_number"])
    dp.verify_page_title(ui_data["details_page_title"],True, source_city,dest_city)
    dp.click_continue_button()
    time.sleep(5)

    # sp = MusafirSeatPageTest(init_driver)
    sp.seat_selection()



    # pp = MusafirPaymentPageTest(init_driver)
    pp.switch_to_payment_frame()
    pp.fill_card_num(input_data["fill_card_num"])
    pp.fill_name_on_card(input_data["fill_name_on_card"])
    pp.fill_month("01")
    pp.fill_year("2027")
    pp.fill_security_code(input_data["fill_security_code"])
    pp.verify_page_title(ui_data["payment_page_title"], True, source_city, dest_city)
    pp.payment_button()
    time.sleep(10)






