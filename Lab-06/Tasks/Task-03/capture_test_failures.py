import argparse
from datetime import datetime, timezone
from pathlib import Path
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

SCREENSHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"


class ScreenshotResult(unittest.TextTestResult):
    def capture_failure(self, test, kind):
        driver = getattr(test, "driver", None)
        if driver is None:
            return

        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
        test_name = test.id().rsplit(".", 1)[-1]
        name = f"task-03-{kind}-{test_name}-{timestamp}.png"
        target = SCREENSHOTS / name
        try:
            SCREENSHOTS.mkdir(parents=True, exist_ok=True)
            if not driver.save_screenshot(str(target)):
                raise OSError(f"Could not save {name}")
            self.stream.writeln(f"{kind.capitalize()} screenshot saved: {name}")
        except Exception as error:
            self.stream.writeln(f"Screenshot unavailable: {error}")

    def addFailure(self, test, err):
        self.capture_failure(test, "failure")
        super().addFailure(test, err)

    def addError(self, test, err):
        self.capture_failure(test, "error")
        super().addError(test, err)

    def addSubTest(self, test, subtest, err):
        if err is not None:
            kind = "failure" if issubclass(err[0], test.failureException) else "error"
            self.capture_failure(test, kind)
        super().addSubTest(test, subtest, err)


class PageTitleTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.addCleanup(self.driver.quit)
        self.driver.maximize_window()
        self.driver.get("https://www.python.org/")
        WebDriverWait(self.driver, 15).until(lambda browser: browser.execute_script(
            "return document.readyState === 'complete' && document.fonts.status === 'loaded';"
        ))

    def test_page_title(self):
        self.assertIn("Python.org", self.driver.title)

    def test_intentional_assertion_failure(self):
        self.assertEqual(self.driver.title, "This title intentionally differs")

    def test_intentional_error(self):
        self.driver.find_element(By.ID, "lab-06-intentionally-missing-element")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--demo-failure", action="store_true")
    parser.add_argument("--demo-error", action="store_true")
    options, unittest_args = parser.parse_known_args()

    selected_tests = []
    if options.demo_failure:
        selected_tests.append("PageTitleTest.test_intentional_assertion_failure")
    if options.demo_error:
        selected_tests.append("PageTitleTest.test_intentional_error")

    runner = unittest.TextTestRunner(verbosity=2, resultclass=ScreenshotResult)
    unittest.main(
        argv=[__file__, *unittest_args],
        defaultTest=selected_tests or ["PageTitleTest.test_page_title"],
        testRunner=runner,
    )
