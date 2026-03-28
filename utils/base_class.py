
import os
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait


class BaseClass:
    def __init__(self, base_url):
        self.options = webdriver.ChromeOptions()
        if os.getenv("HEADLESS", "0") == "1":
            self.options.add_argument("--headless=new")
            self.options.add_argument("--window-size=1920,1080")
        else:
            self.options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(options=self.options)
        self.driver.get(base_url)
        self.driver.implicitly_wait(120)
        self.wait = WebDriverWait(self.driver, 60)

    def take_screenshot(self):
        # Specify the directory where the screenshot will be saved
        screenshot_directory = "..\\screenshots"  # Change to your desired directory

        # Create the directory if it doesn't exist
        if not os.path.exists(screenshot_directory):
            os.makedirs(screenshot_directory)
        # Generate a timestamped filename
        current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        screenshot_filename = f"screenshot_{current_time}.png"

        # Full path to save the screenshot
        screenshot_path = os.path.join(screenshot_directory, screenshot_filename)

        # Take the screenshot and save it to the specified directory
        self.driver.save_screenshot(screenshot_path)
        print(f"Screenshot saved at: {screenshot_path}")

    def switch_to_window(self, idx):
        handles = self.driver.window_handles
        self.driver.switch_to.window(handles[idx])
        print("Switched to child window> " + str(idx))

    def close_browser(self):
        self.driver.quit()