from selenium.webdriver.common.by import By


class GlobalLocators:
    AVAILABLE_DATES = (By.XPATH, "//ul[@class='dates']//li[not(contains(@class, 'invalid'))]")
    NEXT_MONTH = (By.XPATH, "//a[text()='forward']")

class MusafirHomePageLocators:
    # object repository
    flights_tab = (By.XPATH, "//label[normalize-space (text())=('Flights')]")
    from_city = (By.XPATH, "//input[@name='Origin'] ")
    to_city = (By.XPATH, "//input[@name='Destination']")
    leave_on = (By.XPATH, "//input[@name='StartDate']")
    leave_on_date = (By.XPATH, "//li[@date='2026-02-26']")
    return_on = (By.XPATH, "//input[@name='EndDate']")
    return_on_date = (By.XPATH, "//li[@date='2026-02-27']")
    adults_dd = (By.XPATH, "//select[@name='AdultsFlight']")
    children_dd = (By.XPATH, "//select[@name='ChildrenFlight']")
    infants_dd = (By.XPATH, "//select[@name='InfantsFlight']")
    find_flights = (By.XPATH, "//i[normalize-space (text())=('Find flights')]")

class MusafirBookPageLocators:
    book_button = (By.XPATH, "//button[normalize-space(text())=('Book')]")
    heading = (By.CSS_SELECTOR, "h2.FlightListAppBarComponent__ut-header__heading___NMspy")

class MusafirDetailsPageLocators:
    title_dropdown = (By.XPATH, "//select[@data-value-rule='required']")
    first_name = (By.XPATH, "//input[@placeholdevalue='First name']")
    middle_name = (By.XPATH, "//input[@placeholdevalue='Middle name (optional)']")
    last_name = (By.XPATH, "//input[@placeholdevalue='Last name']")
    email_id = (By.XPATH, "//input[@type='email']")
    phone_no = (By.XPATH, "//input[@id='txtContactNumber']")
    continue_btn = (By.XPATH, "//a[@id='btnContinue']")

class MusafirSeatPageLocators:
    skip_button = (By.XPATH, "//a[@id='btnSkipAncillary']")

class MusafirPaymentPageLocators:
    payment_frame = (By.XPATH, "//div[@id='divPaymentPanel']/descendant::iframe")
    card_num = (By.XPATH, "//input[@id='txtCreditCardNumber']")
    name_on_card = (By.XPATH, "//input[@id='txtCreditCardNameAsOnCard']")
    month_dd = (By.XPATH, "//select[@id='ddlCreditCardExpiryMonth']")
    year_dd = (By.XPATH, "//select[@id='ddlCreditCardExpiryYear']")
    security_code = (By.XPATH, "//input[@id='txtCreditCardCVV']")
    pay_button = (By.XPATH, "//a[@id='btnPay']")

