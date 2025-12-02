from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import HomePageLocators, SignupPageLocators

BASE_URL = "https://websites.co.in/"


def click_create_website(driver):
    driver.find_element(*HomePageLocators.CREATE_WEBSITE_BTN).click()
    driver.switch_to.window(driver.window_handles[-1])


def test_negative_invalid_email(driver):
    driver.get(BASE_URL)

    click_create_website(driver)

    wait = WebDriverWait(driver, 10)

    wait.until(EC.visibility_of_element_located(SignupPageLocators.FULL_NAME))

    driver.find_element(*SignupPageLocators.FULL_NAME).send_keys("Demo User")
    driver.find_element(*SignupPageLocators.EMAIL).send_keys("abc@")
    driver.find_element(*SignupPageLocators.PHONE).send_keys("9876543210")
    driver.find_element(*SignupPageLocators.PASSWORD).send_keys("Password123!")

    # Accept terms
    driver.find_element(*SignupPageLocators.TERMS_CHECKBOX).click()

    driver.find_element(*SignupPageLocators.SUBMIT_BTN).click()

    # Wait for the error message
    error_element = wait.until(
        EC.visibility_of_element_located(SignupPageLocators.EMAIL_ERROR)
    )

    error_text = error_element.text.strip()
    print("Email validation error:", error_text)

    assert error_text == "Please enter a valid email address."
