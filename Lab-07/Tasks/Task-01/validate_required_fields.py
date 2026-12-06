from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

FORM_URL = "https://demoqa.com/automation-practice-form"
SCREENSHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
REQUIRED_FIELDS = {
    "First name": "firstName",
    "Last name": "lastName",
    "Gender": "gender-radio-1",
    "Mobile number": "userNumber",
}


def main():
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    with webdriver.Chrome() as driver:
        driver.get(FORM_URL)
        wait = WebDriverWait(driver, 15)
        first_name = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
        original_border = first_name.value_of_css_property("border-color")
        driver.execute_script(
            "document.querySelectorAll('#fixedban, #adplus-anchor, footer')"
            ".forEach(element => element.remove());"
        )
        submit = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit)
        submit.click()

        for label, field_id in REQUIRED_FIELDS.items():
            field = driver.find_element(By.ID, field_id)
            message = field.get_property("validationMessage")
            missing = driver.execute_script("return arguments[0].validity.valueMissing;", field)
            assert missing and message, f"{label} did not return required-field feedback."
            print(f"{label}: {message}")

        assert not driver.find_elements(By.CSS_SELECTOR, "[role='dialog']"), "The form submitted."
        final_border = first_name.value_of_css_property("border-color")
        print(f"First-name border before submission: {original_border}")
        print(f"First-name border after submission: {final_border}")

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});"
            "arguments[0].reportValidity();",
            first_name,
        )
        path = SCREENSHOTS / "task-01-empty-required-fields.png"
        if not driver.save_screenshot(str(path)):
            raise OSError(f"Could not save {path.name}")
        print("Verification: PASSED. Required fields blocked the empty submission.")


if __name__ == "__main__":
    main()
