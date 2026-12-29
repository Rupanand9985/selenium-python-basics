"""
Test: open SauceDemo and verify the page title.
Expected: the browser tab title is "Swag Labs".
"""

from selenium import webdriver

driver = webdriver.Chrome()

try:
    driver.get("https://www.saucedemo.com")

    assert "saucedemo" in driver.current_url, f"Wrong page: {driver.current_url}"
    print("URL test passed ✅")

    print(driver.title)

    assert "Swag Labs" == driver.title, f"Wrong Title: {driver.title}"
    print("Title test passed")

finally:
    driver.quit()
