from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

FORM_URL = "https://demoqa.com/automation-practice-form"
SCREENSHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"


def main():
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    with webdriver.Chrome() as driver:
        driver.get(FORM_URL)
        phone = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.ID, "userNumber"))
        )
        driver.execute_script(
            "document.querySelectorAll('#fixedban, #adplus-anchor, footer')"
            ".forEach(element => element.remove());"
            "arguments[0].scrollIntoView({block: 'center'});",
            phone,
        )

        phone.send_keys("abcdefghij")
        value = phone.get_property("value")
        message = phone.get_property("validationMessage")
        valid = driver.execute_script("return arguments[0].validity.valid;", phone)
        accepts_letter_keystrokes = any(character.isalpha() for character in value)
        print(f"Value after typing letters: {value!r}")
        print(f"Letter keystrokes accepted: {accepts_letter_keystrokes}")
        print(f"Alphabetical input valid: {valid}")
        print(f"Validation message: {message}")
        assert not valid and message, "The field failed to reject the invalid phone value."

        submit = driver.find_element(By.ID, "submit")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit)
        submit.click()
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});"
            "arguments[0].reportValidity();",
            phone,
        )
        path = SCREENSHOTS / "task-02-alphabetical-phone.png"
        if not driver.save_screenshot(str(path)):
            raise OSError(f"Could not save {path.name}")

        phone.clear()
        phone.send_keys("0312345678")
        assert phone.get_property("value") == "0312345678"
        assert driver.execute_script("return arguments[0].validity.valid;", phone)
        assert not phone.get_property("validationMessage")
        print("Ten-digit control: Accepted.")
        print("Phone format validation: PASSED.")
        if accepts_letter_keystrokes:
            print("Observation: DemoQA lets users type letters and rejects the value at validation.")


if __name__ == "__main__":
    main()
