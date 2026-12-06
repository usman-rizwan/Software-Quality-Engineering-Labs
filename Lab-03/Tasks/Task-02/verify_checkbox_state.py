from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


with webdriver.Chrome() as driver:
    driver.get("https://demoqa.com/automation-practice-form")
    wait = WebDriverWait(driver, 15)
    driver.execute_script(
        "document.querySelectorAll('#fixedban, #adplus-anchor, footer')"
        ".forEach(element => element.remove());"
    )

    checkbox = wait.until(EC.presence_of_element_located((By.ID, "hobbies-checkbox-1")))
    label = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)

    initial = checkbox.is_selected()
    label.click()
    first_click = checkbox.is_selected()
    label.click()
    second_click = checkbox.is_selected()

    print("Checkbox: Sports (hobbies-checkbox-1)")
    print("Initial state:", initial)
    print("After first click:", first_click)
    print("After second click:", second_click)
    assert first_click != initial and second_click == initial
    print("Verification: PASSED")
