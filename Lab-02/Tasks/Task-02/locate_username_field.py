from selenium import webdriver
from selenium.webdriver.common.by import By

with webdriver.Chrome() as driver:
    driver.get("https://the-internet.herokuapp.com/login")

    locators = (
        (By.ID, "username"),
        (By.NAME, "username"),
        (By.CSS_SELECTOR, "input#username"),
        (By.XPATH, "//input[@id='username']"),
    )
    for strategy, selector in locators:
        field = driver.find_element(strategy, selector)
        assert field.get_attribute("id") == "username"
        print(f"[{strategy}] Located username field ({field.tag_name}).")
