from selenium.webdriver.common.by import By

class HomePageLocators:
    CREATE_WEBSITE_BTN = (By.CSS_SELECTOR, "a[href='/register'] button")

class SignupPageLocators:
    FULL_NAME = (By.ID, "name")
    EMAIL = (By.ID, "email")
    PHONE = (By.ID, "phone")
    PASSWORD = (By.ID, "password")

    TERMS_CHECKBOX = (By.ID, "terms_privacy")
    SUBMIT_BTN = (By.ID, "register")

    EMAIL_ERROR = (By.ID, "validation-suggestion-email")
