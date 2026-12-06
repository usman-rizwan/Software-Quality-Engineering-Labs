from selenium import webdriver
from selenium.webdriver.common.by import By

with webdriver.Chrome() as driver:
    driver.get("https://the-internet.herokuapp.com/tables")
    xpath = "//table[@id='table1']/tbody/tr[3]/td[2]"
    cell = driver.find_element(By.XPATH, xpath)
    print("Target XPath Expression:", xpath)
    print("Located Table Cell Content:", cell.text)
