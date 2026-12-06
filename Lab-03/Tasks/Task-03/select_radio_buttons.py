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

    radio_ids = {"Male": "gender-radio-1", "Female": "gender-radio-2", "Other": "gender-radio-3"}
    wait.until(EC.presence_of_element_located((By.ID, radio_ids["Male"])))

    def selection_states():
        return {
            name: driver.find_element(By.ID, radio_id).is_selected()
            for name, radio_id in radio_ids.items()
        }

    print("Initial states:", selection_states())
    for choice in ("Male", "Female"):
        label_selector = f"label[for='{radio_ids[choice]}']"
        label = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, label_selector)))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)
        label.click()

        states = selection_states()
        print(f"After selecting {choice}: {states}")
        assert states[choice] and sum(states.values()) == 1
    print("Verification: PASSED")
