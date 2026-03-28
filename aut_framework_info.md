# 🚀 Automation Framework in Python Selenium

An **Automation Framework** in **Python Selenium** is a structured set of guidelines and tools that helps create, organize, and maintain automated test scripts efficiently. It’s like a blueprint to ensure your tests are reusable, scalable, and easy to maintain.

## 🎯 Key Components of a Selenium Automation Framework

1. **WebDriver**  
   - Controls the browser (Chrome, Firefox, Edge, etc.) and interacts with web elements.

2. **Programming Language (Python)**  
   - Python provides easy syntax and powerful libraries like `unittest`, `pytest`, `Behave`, etc., to manage tests.

3. **Test Framework**  
   - **`unittest`**: Built-in Python module for unit testing.  
   - **`pytest`**: More advanced with fixtures, parameterization, and detailed reporting.  
   - **`Behave`**: Supports BDD (Behavior-Driven Development).

4. **Page Object Model (POM)**  
   - Separates test logic from UI elements, making tests cleaner and easier to maintain.  

   Example:
   ```python
   class LoginPage:
       def __init__(self, driver):
           self.driver = driver
           self.username_input = "username"
           self.password_input = "password"
           self.login_button = "login"

       def login(self, user, password):
           self.driver.find_element_by_id(self.username_input).send_keys(user)
           self.driver.find_element_by_id(self.password_input).send_keys(password)
           self.driver.find_element_by_id(self.login_button).click()
   ```

5. **Test Data Management**  
   - Use **CSV**, **JSON**, **Excel**, or **Databases** to keep data separate from scripts.

6. **Logging & Reporting**  
   - **`pytest-html`**: Generates HTML reports.  
   - **`allure-pytest`**: Fancy reports with screenshots and logs.  
   - **`logging`**: Python’s logging module for debug/info/error levels.

7. **Error Handling & Assertions**  
   - **Try-Except** for handling exceptions gracefully.  
   - **Assertions** like `assert "Dashboard" in driver.title`.

8. **CI/CD Integration**  
   - Tools like **Jenkins**, **GitLab CI**, **Azure DevOps** to run tests automatically on code changes.

---

## 🛠️ Types of Automation Frameworks in Selenium with Python

1. **Linear Scripting Framework** (Record & Playback — not recommended for scalability)
2. **Data-Driven Framework** (Separate test data from scripts)
3. **Keyword-Driven Framework** (Keywords represent test steps — e.g., `Open_Browser`, `Login`)
4. **Hybrid Framework** (Combination of data-driven, keyword-driven, and POM)

---