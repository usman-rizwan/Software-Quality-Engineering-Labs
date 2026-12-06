from pathlib import Path

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

SCREENSHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
WEBSITES = {
    "wikipedia": ("https://www.wikipedia.org/", "Wikipedia"),
    "python": ("https://www.python.org/", "Python.org"),
    "selenium": ("https://github.com/SeleniumHQ/selenium", "Selenium"),
}


def main():
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    with webdriver.Chrome() as driver:
        driver.maximize_window()
        wait = WebDriverWait(driver, 15)
        for name, (url, expected_title) in WEBSITES.items():
            driver.get(url)
            wait.until(lambda browser: browser.execute_script(
                "return document.readyState === 'complete' && document.fonts.status === 'loaded';"
            ))
            if expected_title not in driver.title:
                raise AssertionError(f"Unexpected title at {url}: {driver.title!r}")

            path = SCREENSHOTS / f"task-01-{name}.png"
            if not driver.save_screenshot(str(path)):
                raise OSError(f"Could not save screenshot: {path}")
            print(f"{driver.title} | {driver.current_url} | {path.name}")

        output = SCREENSHOTS / "task-01-output.png"
        if not driver.save_screenshot(str(output)):
            raise OSError(f"Could not save screenshot: {output}")
        print(f"Final browser output: {output.name}")


if __name__ == "__main__":
    main()
