# Complete Selenium Framework in Python with Pytest, Allure Reporting, and Configuration Files

Here's how to create a complete Selenium framework in Python using:

- **pytest** for test execution.
- **`conftest.py`** for configuration and fixtures.
- **`pytest.ini`** for Pytest configuration.
- **Allure** for generating reports.

---

## Folder Structure

| Folder/File         | Description                 |
|---------------------|-----------------------------|
| **selenium_framework/** | Root folder                |
| ├── **tests/**          | Contains test files        |
| │   ├── `test_login.py`  | Test for login functionality |
| │   ├── `test_search.py` | Test for search functionality |
| ├── **pages/**          | Contains page object files |
| │   ├── `login_page.py`  | Page object for login page |
| │   ├── `home_page.py`   | Page object for home page  |
| ├── `conftest.py`       | Configuration and fixtures |
| ├── `pytest.ini`        | Pytest configuration file  |
| ├── `requirements.txt`  | List of required dependencies |
| └── `README.md`         | Project documentation      |

### Step 1: Install Dependencies
Create a requirements.txt file and add the necessary dependencies<br>
Install the dependencies:
```bash
    pip install -r requirements.txt
```
### Step 2: Create the conftest.py File
This file defines the fixtures for setting up and tearing down the WebDriver and generating Allure reports.

### Step 3: Create the pytest.ini File
The pytest.ini file configures Pytest options.

```ini
[pytest]
markers =
    login: Test login functionality
    search: Test search functionality
addopts = --alluredir=reports --html=reports/report.html --self-contained-html
testpaths = tests
log_cli = true
log_level = INFO
```
### Step 4: Setup allure 
1. Download Java [https://jdk.java.net/24/]
2. Set JAVA_HOME
3. Install allure-pytest:
    ```bash 
        allure-pytest
    ```
4. Download allure-<version>.zip file from the following link: https://github.com/allure-framework/allure2/releases <br>
→ Create folder Allure in the C:\Program Files directory <br>
→ Unzip allure-<version\>.zip to C:\Program Files<br>Allure [Create a folder named `Allure`]
→ Open Advanced System Settings <br>
→ Click on Environment Variables <br>
→ Select `Path` under System Variables <br>
→ Click on Edit <br>
→ Click on New <br>
→ Add the following path:
  C:\Program Files\Allure\allure-commandline-<version\>\allure-<version\>\bin<br>
→ Check allure version in the Pycharm Terminal:
```bash 
  allure --version
```


### Step 5: Create Page Object Model (POM) Files
pages/login_page.py
pages/home_page.py

### Step 6: Write Test Cases
tests/test_login.py


### Step 7: Run the Tests with Allure Reporting
1. Run Tests:
    ```bash 
    pytest
    ```
2. Run Tests with Allure:
    ```bash 
   pytest --alluredir=allure-results
   ```
3. Run Tests with Logging:
    ```bash 
   pytest -v 
   ```
4. Run using Testcase name:
    ```bash 
   pytest -vk <test_case_name>
   ```
5. Run using Test File name:
    ```bash 
   pytest -v <test_file_name>.py
   ```
6. Generate Allure Report:
	```bash
     allure serve reports
    ```
 
### Step 8: Add Logging (Optional)
You can add logging using the logging module in Python.


## Benefits of This Framework

- **Scalability:** Easy to add new test cases and pages.
- **Reusability:** Uses Page Object Model (POM) for reusable code.
- **Maintainability:** Separation of concerns (POM, test cases, configuration).
- **Reporting:** Allure provides detailed test reports with screenshots, logs, and metrics.

This framework is suitable for small to medium-sized Selenium projects and can be extended for CI/CD integration.
README.md
Displaying README.md.

format 05 test data run -  pytest -v -m smoke if it is regression instead of smoke give regression