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

    button = wait.until(EC.element_to_be_clickable((By.ID, "alertButton")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
    button.click()

    alert = wait.until(EC.alert_is_present())
    print("Alert text:", alert.text)
    alert.accept()
    print("Alert accepted.")
