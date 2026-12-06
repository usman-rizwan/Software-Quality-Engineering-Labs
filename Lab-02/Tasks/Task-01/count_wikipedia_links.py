from selenium import webdriver
from selenium.webdriver.common.by import By

with webdriver.Chrome() as driver:
    driver.get("https://www.wikipedia.org")
    links = driver.find_elements(By.TAG_NAME, "a")
    print(f"Total number of anchor links found on Wikipedia: {len(links)}")
