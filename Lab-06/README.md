# Lab-06 · Taking Screenshots

| Task | Assignment | Source | Evidence |
| --- | --- | --- | --- |
| Task-01 | 16. Capture the browser viewport on three websites | [Python](Tasks/Task-01/capture_three_websites.py) | [Wikipedia](Output/screenshots/task-01-wikipedia.png) · [Python.org](Output/screenshots/task-01-python.png) · [Selenium project](Output/screenshots/task-01-selenium.png) · [Final browser output](Output/screenshots/task-01-output.png) · [Console](Output/results/task-01-output.txt) |
| Task-02 | 17. Capture only the Python.org header element | [Python](Tasks/Task-02/capture_header_element.py) | [Header element](Output/screenshots/task-02-header-element.png) · [Full browser viewport](Output/screenshots/task-02-output.png) · [Console](Output/results/task-02-output.txt) |
| Task-03 | 18. Save a timestamped screenshot on failure | [Python](Tasks/Task-03/capture_test_failures.py) | [Assertion failure](Output/screenshots/task-03-failure-test_intentional_assertion_failure-20261206-165010-925247.png) · [Runtime error](Output/screenshots/task-03-error-test_intentional_error-20261206-165010-936241.png) · [Passing run](Output/results/task-03-output.txt) · [Failure log](Output/results/task-03-intentional-failure.txt) · [Error log](Output/results/task-03-intentional-error.txt) |

Task 01 uses Selenium's official GitHub repository as the third site. Task 02 includes the full browser viewport to show where the captured header appears.

Task 03 passes on a normal run. Each demonstration below deliberately exits with status 1 and saves a timestamped browser screenshot before closing Chrome.

```bash
python Lab-06/Tasks/Task-03/capture_test_failures.py --demo-failure
python Lab-06/Tasks/Task-03/capture_test_failures.py --demo-error
```
