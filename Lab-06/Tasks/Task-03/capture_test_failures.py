import argparse
from datetime import datetime, timezone
from pathlib import Path
import unittest

from selenium import webdriver

SCREENSHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"


class ScreenshotResult(unittest.TextTestResult):
    def capture_failure(self, test):
        driver = getattr(test, "driver", None)
        if driver is None:
            return

        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
        test_name = "-".join(test.id().rsplit(".", 2)[-2:])
        name = f"task-03-{test_name}-{timestamp}.png"
        target = SCREENSHOTS / name
        try:
            SCREENSHOTS.mkdir(parents=True, exist_ok=True)
            if not driver.save_screenshot(str(target)):
                raise OSError(f"Could not save {name}")
            self.stream.writeln(f"Failure screenshot saved: {name}")
        except Exception as error:
            self.stream.writeln(f"Screenshot unavailable: {error}")

    def addFailure(self, test, err):
        self.capture_failure(test)
        super().addFailure(test, err)

    def addError(self, test, err):
        self.capture_failure(test)
        super().addError(test, err)

    def addSubTest(self, test, subtest, err):
        if err is not None:
            self.capture_failure(test)
        super().addSubTest(test, subtest, err)


class PageTitleTest(unittest.TestCase):
    expected_title = "Example Domain"

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.addCleanup(self.driver.quit)

    def test_page_title(self):
        self.driver.get("https://example.com/")
        self.assertEqual(self.driver.title, self.expected_title)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--demo-failure", action="store_true")
    options, unittest_args = parser.parse_known_args()
    if options.demo_failure:
        PageTitleTest.expected_title = "This title intentionally differs"

    runner = unittest.TextTestRunner(verbosity=2, resultclass=ScreenshotResult)
    unittest.main(argv=[__file__, *unittest_args], testRunner=runner)
