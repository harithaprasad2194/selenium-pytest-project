import datetime
import json
import os
from configparser import ConfigParser

import pytest


from pages.musafir_page01_home_page_format03 import MusafirHomePageTest
from pages.musafir_page02_book_page_format03 import MusafirBookPageTest
from pages.musafir_page03_details_page_format03 import MusafirDetailPageTest
from pages.musafir_page04_payment_page_format03 import MusafirPaymentPageTest
from pages.musafir_page05_seat_page_format03 import MusafirSeatPageTest
from utils.base_class import BaseClass
'''FORMAT1
base_url="https://in.musafir.com/"

@pytest.fixture(scope="session", autouse=True)
def init_driver():
    """Fixture to initialize WebDriver."""
    b = BaseClass(base_url)
    yield b
    b.close_browser()
'''


'''Format 2'''


@pytest.fixture(scope="session", autouse=True)
def init_driver():
    """Fixture to initialize WebDriver."""
    # b = BaseClass(os.getenv("URL"))
    b = BaseClass(os.getenv("URL_GOOGLE"))
    yield b
    b.close_browser()

@pytest.fixture
def pages(init_driver):
    # create a directory name as pages and call classes from there each locators pages
    pages = {"home_page": MusafirHomePageTest(init_driver),
             "book_page": MusafirBookPageTest(init_driver),
             "detail_page": MusafirDetailPageTest(init_driver),
             "seat_page": MusafirSeatPageTest(init_driver),
             "payment_page": MusafirPaymentPageTest(init_driver),
             }
    return pages
@pytest.fixture(scope="session")
def test_data():
    # Read data from config file
    data_config = ConfigParser()
    data_config.read(
        os.path.join(os.path.dirname(__file__), "resources",
                     os.environ["DATA_CONFIG_PATH"])
    )
    data = dict(data_config["TESTDATA"])
    with open(os.path.join(os.path.dirname(__file__), "resources", os.environ["UI_DATA"]), "r") as f:
        ui_data = json.load(f)
    return data, ui_data

def pytest_addoption(parser):
    """
    Add a custom --alluredir option or set it dynamically if not provided.
    """
    parser.addoption(
        "--allure-dir",
        action="store",
        default=None,
        help="Set the directory for Allure results."
    )


def pytest_configure(config):
    if os.getenv("ALLURE_REPORT", "0") == "0":
        print("ALLURE_REPORT=0 -> Skipping Allure report generation.")
        return  # Skip all Allure-specific setup
    # Generate and dynamically write data into environment.properties
    # Get environment variables or other dynamic data
    base_url = os.getenv("URL")
    current_time = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    # Prepare the data in key-value format
    env_data = f"""
        test_env=qa
         base_url={base_url}
         os="Windows 11"
         browser="Chrome"
         execution_date_time = {current_time}
         """
    # Set --alluredir dynamically based on the current date and time.
    # Ensure the allure-reports folder is generated in the root of the project
    root_dir = os.path.abspath(os.path.dirname(__file__))  # Get the root directory (where the conftest file is)
    allure_dir = os.path.join(root_dir, "reports", f"allure-results-{current_time}")
    # Create the directory if it does not exist
    os.makedirs(allure_dir, exist_ok=True)
    # Set the dynamic directory in pytest config
    config.option.allure_report_dir = allure_dir
    config.option.allure_results_dir = allure_dir

    print(f"Allure results directory dynamically set to: {allure_dir}")
    # Write to environment.properties file
    with open(os.path.join(allure_dir, "environment.properties"), "w") as file:
        file.write(env_data)


@pytest.hookimpl(tryfirst=True)
def pytest_sessionfinish(session):
    """
        Generate the Allure report at the end of the test session.
    """
    if os.getenv("ALLURE_REPORT", "0") == "1":
        allure_results_dir = session.config.option.allure_results_dir
        print(f"\nGenerating Allure report at: {allure_results_dir}")
        os.system(f'allure serve "{allure_results_dir}"')
        try:
            os.system(f'allure serve "{allure_results_dir}"')
        except KeyboardInterrupt:
            print("Allure server closed. Ignoring KeyboardInterrupt.")

    else:
        print("ALLURE_REPORT=0 -> Allure report generation skipped.")
