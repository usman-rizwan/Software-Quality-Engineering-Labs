from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select


with webdriver.Chrome() as driver:
    driver.get("https://the-internet.herokuapp.com/dropdown")
    wait = WebDriverWait(driver, 15)

    dropdown = Select(wait.until(EC.presence_of_element_located((By.ID, "dropdown"))))
    print("Initially selected:", dropdown.first_selected_option.text)

    dropdown.select_by_visible_text("Option 1")
    print("After selecting by visible text:", dropdown.first_selected_option.text)
    assert dropdown.first_selected_option.text == "Option 1"

    dropdown.select_by_index(2)
    print("After selecting by index:", dropdown.first_selected_option.text)
    assert dropdown.first_selected_option.get_attribute("value") == "2"

    dropdown.select_by_value("1")
    print("After selecting by value:", dropdown.first_selected_option.text)
    assert dropdown.first_selected_option.get_attribute("value") == "1"
    print("Verification: PASSED")
