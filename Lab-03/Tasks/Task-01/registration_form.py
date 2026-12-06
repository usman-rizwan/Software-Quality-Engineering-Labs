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

    values = {
        "firstName": "Ali",
        "lastName": "Ahmed",
        "userEmail": "ali.ahmed@example.com",
        "userNumber": "0312345678",
    }
    for field_id, value in values.items():
        field = wait.until(EC.visibility_of_element_located((By.ID, field_id)))
        field.clear()
        field.send_keys(value)

    label = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='gender-radio-1']")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)
    label.click()

    labels = ("First Name", "Last Name", "Email", "Mobile")
    for (field_id, expected), label in zip(values.items(), labels):
        actual = driver.find_element(By.ID, field_id).get_attribute("value")
        print(f"{label}: {actual}")
        assert actual == expected, f"Unexpected {label}: {actual}"

    selected = driver.find_element(By.ID, "gender-radio-1").is_selected()
    print("Male selected:", selected)
    assert selected, "Male radio button was not selected."
    print("Verification: PASSED")
