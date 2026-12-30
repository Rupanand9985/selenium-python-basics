"""
Test: open SauceDemo and verify the page title.
Expected: the browser tab title is "Swag Labs".
"""
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

driver = webdriver.Chrome()

try:
    driver.get("https://www.saucedemo.com")

    assert "saucedemo" in driver.current_url, f"Wrong page: {driver.current_url}"
    print("URL test passed ✅")

    print(driver.title)

    assert "Swag Labs" == driver.title, f"Wrong Title: {driver.title}"
    print("Title test passed")

    element = driver.find_element(By.ID, "user-name")
    element.send_keys("standard_user")
    time.sleep(10)
    element = driver.find_element(By.ID, "password")
    element.send_keys("secret_sauce")
    time.sleep(10)
    element = driver.find_element(By.ID, "login-button")
    element.click()
    target: WebElement = driver.find_element(By.CLASS_NAME, "inventory_item_desc")
    element = driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie")
    element.click()
    target: WebElement = driver.find_element(By.CLASS_NAME, "shopping_cart_link")




finally:
    time.sleep(30)
    driver.quit()
