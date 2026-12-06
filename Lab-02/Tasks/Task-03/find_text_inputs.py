from selenium import webdriver
from selenium.webdriver.common.by import By

with webdriver.Chrome() as driver:
    driver.get("https://www.w3schools.com/html/html_forms.asp")
    inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
    print(f"Total input elements of type 'text' found: {len(inputs)}")

    for index, element in enumerate(inputs, start=1):
        field_id = element.get_attribute("id") or "None"
        name = element.get_attribute("name") or "None"
        value = element.get_attribute("value") or "None"
        print(f'Input #{index} -> id="{field_id}", name="{name}", value="{value}"')
