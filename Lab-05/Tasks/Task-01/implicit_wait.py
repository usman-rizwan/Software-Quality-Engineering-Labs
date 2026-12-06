from time import perf_counter

from selenium import webdriver
from selenium.webdriver.common.by import By

with webdriver.Chrome() as driver:
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")

    start = perf_counter()
    button = driver.find_element(By.ID, "visibleAfter")
    elapsed = perf_counter() - start

    print("Button text:", button.text)
    print("Button visible:", button.is_displayed())
    print(f"Time to locate: {elapsed:.2f} seconds")
    assert button.is_displayed()
