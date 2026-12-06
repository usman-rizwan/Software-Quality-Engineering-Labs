from time import perf_counter

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

PAGE = "https://demoqa.com/dynamic-properties"


def measure_implicit(element_id):
    with webdriver.Chrome() as driver:
        driver.implicitly_wait(10)
        driver.get(PAGE)
        start = perf_counter()
        element = driver.find_element(By.ID, element_id)
        elapsed = perf_counter() - start
        return elapsed, element.is_enabled()


def measure_explicit(condition):
    with webdriver.Chrome() as driver:
        driver.get(PAGE)
        start = perf_counter()
        element = WebDriverWait(driver, 15).until(condition)
        elapsed = perf_counter() - start
        return elapsed, element.is_enabled()


if __name__ == "__main__":
    enabled_button = (By.ID, "enableAfter")
    visible_button = (By.ID, "visibleAfter")

    elapsed, enabled = measure_implicit("enableAfter")
    print(f"Implicit wait for enableAfter presence: {elapsed:.2f} s (enabled: {enabled})")
    elapsed, _ = measure_implicit("visibleAfter")
    print(f"Implicit wait for visibleAfter presence: {elapsed:.2f} s")

    elapsed, enabled = measure_explicit(EC.element_to_be_clickable(enabled_button))
    print(f"Explicit wait for enableAfter clickability: {elapsed:.2f} s (enabled: {enabled})")
    elapsed, _ = measure_explicit(EC.visibility_of_element_located(visible_button))
    print(f"Explicit wait for visibleAfter visibility: {elapsed:.2f} s")

    print("Implicit waits look for DOM presence. Explicit waits can check visibility or clickability.")
