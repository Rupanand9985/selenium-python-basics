"""
Test: open SauceDemo and verify the page title.
Expected: the browser tab title is "Swag Labs".
"""

from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com")

print(driver.title)

assert "Swag Labs" == driver.title, f"Wrong Title: {driver.title}"
print("Title test passed")


driver.quit()
