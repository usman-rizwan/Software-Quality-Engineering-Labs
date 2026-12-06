from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


with webdriver.Chrome() as driver:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)
    driver.execute_script(
        "document.querySelectorAll('#fixedban, #adplus-anchor, footer')"
        ".forEach(element => element.remove());"
    )

    enabled_button = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    enabled_button.click()
    print("Enable-after button clicked:", enabled_button.text)

    color_button = wait.until(EC.visibility_of_element_located((By.ID, "colorChange")))
    print("Color change element visible:", color_button.text)

    visible_button = wait.until(EC.element_to_be_clickable((By.ID, "visibleAfter")))
    visible_button.click()
    print("Visible-after button clicked:", visible_button.text)
