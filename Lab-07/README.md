# Lab-07 · Form Validation

| Task | Assignment | Source | Evidence |
| --- | --- | --- | --- |
| Task-01 | 19. Submit the DemoQA form with all required fields empty | [Python](Tasks/Task-01/validate_required_fields.py) | [Screenshot](Output/screenshots/task-01-empty-required-fields.png) · [Validation messages](Output/results/task-01-output.txt) |
| Task-02 | 20. Enter letters in the mobile number field and verify rejection | [Python](Tasks/Task-02/validate_phone_number.py) | [Screenshot](Output/screenshots/task-02-alphabetical-phone.png) · [Validation results](Output/results/task-02-output.txt) |
| Task-03 | 21. Enter mismatched passwords and verify the confirmation error | [Python](Tasks/Task-03/validate_password_confirmation.py) · [Practice form](Tasks/Task-03/password_confirmation.html) | [Screenshot](Output/screenshots/task-03-password-mismatch.png) · [Validation results](Output/results/task-03-output.txt) |

DemoQA blocked empty required fields and provided validation messages for the first name, last name, gender, and mobile number. Its first-name border color was recorded alongside the messages.

DemoQA allowed letters to be typed into the mobile field, then rejected the value through the numeric pattern. A ten-digit value passed the field's validation.

Task 21 uses a local practice page because the DemoQA form has no password confirmation field. It checks the error for mismatched values and verifies that the error clears with matching values.
