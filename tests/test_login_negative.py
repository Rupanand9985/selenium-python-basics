"""
Test: data-driven negative login tests on SauceDemo.Expected: each wrong login shows the correct error message.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

# Test data: (username, password, expected error)
login_cases = [
    ("standard_user", "wrong_sauce", "Epic sadface: Username and password do not match any user in this service"),
    ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
    ("", "secret_sauce", "Epic sadface: Username is required"),
    ("standard_user", "", "Epic sadface: Password is required"),
]

driver = webdriver.Chrome()
driver.maximize_window()

try:
    passed = 0

    for username, password, expected in login_cases:
        # Arrange: fresh page for every case
        driver.get("https://www.saucedemo.com")

        # Act: log in with this row's data
        driver.find_element(By.ID, "user-name").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)
        driver.find_element(By.ID, "login-button").click()

        # Assert: record the result, don't stop
        error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        if error.text == expected and "inventory.html" not in driver.current_url:
            print(f"✅ PASS: '{username}' / '{password}'")
            passed += 1
        else:
            print(f"❌ FAIL: '{username}' / '{password}' ➡️ got: {error.text}")

    print(f"\nNegative login tests: {passed} of {len(login_cases)} passed")
    assert passed == len(login_cases), "Some negative login tests failed"

finally:
    driver.quit()