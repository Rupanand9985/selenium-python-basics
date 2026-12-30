"""
Test: type a username into the SauceDemo login form.
Expected: the Username box contains "standard_user".
"""
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()  
driver.get("https://www.saucedemo.com/")
time.sleep(5)

# try:
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
time.sleep(5)

button = driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie")
driver.execute_script("arguments[0].scrollIntoView();",button)
time.sleep(10)
button.click()

driver.find_element(By.CLASS_NAME, "shopping_cart_container").click()
driver.find_element(By.ID, "checkout").click()
time.sleep(10)

driver.find_element(By.ID, "first-name").send_keys("Anand")
driver.find_element(By.ID, "last-name").send_keys("P")
driver.find_element(By.ID, "postal-code").send_keys("500081")
time.sleep(10)

driver.find_element(By.ID, "continue").click()
time.sleep(10)

driver.find_element(By.ID, "finish").click()
# finally:
#driver.quit()






