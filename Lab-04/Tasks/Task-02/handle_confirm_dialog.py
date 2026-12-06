from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


with webdriver.Chrome() as driver:
    driver.get("https://demoqa.com/alerts")
    wait = WebDriverWait(driver, 15)
    driver.execute_script(
        "document.querySelectorAll('#fixedban, #adplus-anchor, footer')"
        ".forEach(element => element.remove());"
    )

    button = wait.until(EC.element_to_be_clickable((By.ID, "confirmButton")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
    button.click()

    confirm = wait.until(EC.alert_is_present())
    print("Confirm text:", confirm.text)
    confirm.dismiss()

    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult"))).text
    print("Page result:", result)
    assert "Cancel" in result
