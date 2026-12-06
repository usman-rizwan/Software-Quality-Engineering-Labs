from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SCREENSHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"


def main():
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    with webdriver.Chrome() as driver:
        driver.maximize_window()
        driver.get("https://www.python.org/")
        wait = WebDriverWait(driver, 15)
        wait.until(lambda browser: browser.execute_script(
            "return document.readyState === 'complete' && document.fonts.status === 'loaded';"
        ))
        header = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "header.main-header"))
        )
        page = SCREENSHOTS / "task-02-output.png"
        if not driver.save_screenshot(str(page)):
            raise OSError(f"Could not save browser screenshot: {page}")
        print(f"Full browser viewport: {page.name}")

        path = SCREENSHOTS / "task-02-header-element.png"
        if not header.screenshot(str(path)):
            raise OSError(f"Could not save element screenshot: {path}")
        print(f"Captured header.main-header from {driver.current_url} as {path.name}")


if __name__ == "__main__":
    main()
