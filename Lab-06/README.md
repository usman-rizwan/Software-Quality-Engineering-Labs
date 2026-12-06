# Lab-06 · Taking Screenshots

| Task | Assignment | Source | Evidence |
| --- | --- | --- | --- |
| Task-01 | 16. Capture the browser viewport on three websites | [Python](Tasks/Task-01/capture_three_websites.py) | [Wikipedia](Output/screenshots/task-01-wikipedia.png) · [Python.org](Output/screenshots/task-01-python.png) · [Example Domain](Output/screenshots/task-01-example-domain.png) · [Console](Output/results/task-01-output.txt) |
| Task-02 | 17. Capture only the Python.org header element | [Python](Tasks/Task-02/capture_header_element.py) | [Header screenshot](Output/screenshots/task-02-python-header.png) · [Console](Output/results/task-02-output.txt) |
| Task-03 | 18. Save a timestamped screenshot when a test fails | [Python](Tasks/Task-03/capture_test_failures.py) | [Failure screenshot](Output/screenshots/task-03-PageTitleTest-test_page_title-20261206T164120_154992Z.png) · [Passing run](Output/results/task-03-output.txt) · [Intentional failure](Output/results/task-03-intentional-failure.txt) |

Task 03 passes during a normal run. Run the following command from the repository root to demonstrate how an assertion failure produces a screenshot before the browser closes. The demonstration exits with status 1.

```bash
python Lab-06/Tasks/Task-03/capture_test_failures.py --demo-failure
```
