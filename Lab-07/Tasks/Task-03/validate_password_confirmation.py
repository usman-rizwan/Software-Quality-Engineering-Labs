from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

FIXTURE = Path(__file__).with_name("password_confirmation.html").resolve()
SCREENSHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"


def main():
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    with webdriver.Chrome() as driver:
        driver.get(FIXTURE.as_uri())
        wait = WebDriverWait(driver, 10)
        password = driver.find_element(By.ID, "password")
        confirmation = driver.find_element(By.ID, "confirmation")
        submit = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        password.send_keys("LabOnlyExample123!")
        confirmation.send_keys("LabOnlyDifferent123!")
        submit.click()
        error = wait.until(EC.visibility_of_element_located((By.ID, "confirmation-error"))).text
        path = SCREENSHOTS / "task-03-password-mismatch.png"
        if not driver.save_screenshot(str(path)):
            raise OSError(f"Could not save {path.name}")
        print(f"Mismatched passwords: {error}")
        assert error == "Passwords do not match."
        assert confirmation.get_property("validationMessage") == error
        assert confirmation.get_attribute("aria-invalid") == "true"

        confirmation.clear()
        confirmation.send_keys("LabOnlyExample123!")
        submit.click()
        success = wait.until(EC.visibility_of_element_located((By.ID, "status"))).text
        assert success == "Passwords match."
        assert confirmation.get_property("validationMessage") == ""
        print(f"Matching passwords: {success}")
        print("Verification: PASSED")


if __name__ == "__main__":
    main()
