def test_check(init_driver):
    try:

        exp_title = "Google"
        # Path to ChromeDriver (make sure chromedriver.exe is in PATH or specify full path)
        assert exp_title in init_driver.title
        print("✅ Selenium setup is correct! Page title:", init_driver.title)

    except Exception as e:
        print("❌ Selenium setup failed:", e)


if __name__ == "__main__":
    test_check()