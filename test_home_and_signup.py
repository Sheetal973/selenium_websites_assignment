import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from locators import HomePageLocators, SignupPageLocators

BASE_URL = "https://websites.co.in/"


def random_text(length=6):
    import random, string
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def random_email():
    return f"{random_text()}@example.com"


def click_create_website(driver):
    btn = driver.find_element(*HomePageLocators.CREATE_WEBSITE_BTN)
    driver.execute_script("arguments[0].scrollIntoView(true);", btn)
    btn.click()

    # Scroll the button into view so nothing overlaps it
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)

    # Small wait to ensure UI settles
    WebDriverWait(driver, 3).until(EC.element_to_be_clickable(HomePageLocators.CREATE_WEBSITE_BTN))

    btn.click()

    # Switch to new tab after click
    driver.switch_to.window(driver.window_handles[-1])



def test_homepage_title_and_menu(driver):
    driver.get(BASE_URL)

    assert "Websites" in driver.title

    driver.save_screenshot("homepage.png")


def test_positive_signup_flow(driver):
    driver.get(BASE_URL)

    click_create_website(driver)

    wait = WebDriverWait(driver, 10)

    # Wait for FULL NAME input to appear
    wait.until(EC.visibility_of_element_located(SignupPageLocators.FULL_NAME))

    # Fill fields
    driver.find_element(*SignupPageLocators.FULL_NAME).send_keys("Sheetal Test")
    driver.find_element(*SignupPageLocators.EMAIL).send_keys(random_email())
    driver.find_element(*SignupPageLocators.PHONE).send_keys("8303101096")
    driver.find_element(*SignupPageLocators.PASSWORD).send_keys("Password123!")

    # Accept terms
    driver.find_element(*SignupPageLocators.TERMS_CHECKBOX).click()

    old_url = driver.current_url

    driver.find_element(*SignupPageLocators.SUBMIT_BTN).click()

    # Wait for URL change (moving to Step 2)
    wait.until(EC.url_changes(old_url))

    assert driver.current_url != old_url
