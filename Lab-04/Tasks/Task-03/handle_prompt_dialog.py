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

    name = "MUHAMMAD USMAN"
    button = wait.until(EC.element_to_be_clickable((By.ID, "promtButton")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
    button.click()

    prompt = wait.until(EC.alert_is_present())
    print("Prompt message:", prompt.text)
    prompt.send_keys(name)
    prompt.accept()

    result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult"))).text
    print("Prompt response:", result)
    assert name in result
