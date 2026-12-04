# Selenium BDD Automation Framework

This standalone suite uses Selenium, pytest-bdd, explicit waits, and the Page
Object Model. Its test data is in `data/test_data.json`. Set
`RAHULSHETTY_PASSWORD` in the environment before running; the password is not
stored in the repository.

Run these commands from the repository root:

```powershell
python -m pip install -r "BDD_AUTOMATION FRAMEWORK\requirements.txt"
$env:RAHULSHETTY_PASSWORD = "<demo password>"
python -m pytest -c "BDD_AUTOMATION FRAMEWORK\pytest.ini"
```

Chrome runs headlessly by default. Set `HEADLESS=false` to show the browser
while debugging.

If a test fails, the suite saves a failure-only HTML summary and a screenshot
for each failed test under `BDD_AUTOMATION FRAMEWORK\test-results\<run-id>\`.
Successful runs do not create reports or screenshots.
