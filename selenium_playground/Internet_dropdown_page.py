"""
Test: select the second option from a dropdown.
Expected: "Option 2" is selected.
"""
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
time.sleep(5)

driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Step 1: open the page
    driver.get("https://the-internet.herokuapp.com/dropdown")
    time.sleep(5)

    # Step 2: find the dropdown and wrap it in Select
    dropdown = Select(driver.find_element(By.ID, "dropdown"))

    # Step 3: print every option with its index
    for index, option in enumerate(dropdown.options):
        print(index, option.text)

    # Step 4: select the second real option (index 0 is the placeholder)
    dropdown.select_by_index(2)

    # Step 5: check the result
    selected = dropdown.first_selected_option.text
    assert selected == "Option 2", f"Expected Option 2, got {selected}"
    print("PASS:", selected)

finally:
    driver.quit()












