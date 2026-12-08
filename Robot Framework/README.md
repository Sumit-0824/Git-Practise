# Robot Framework Login Automation

Reusable Robot Framework and Selenium project for validating successful login
to the Practice Test Automation sample login page.

## Requirements

- Python 3.10 or later
- Google Chrome

## Setup (Windows)

From the repository root:

```powershell
py -m venv "Robot Framework\.venv"
& "Robot Framework\.venv\Scripts\python.exe" -m pip install -r "Robot Framework\requirements.txt"
```

Selenium Manager resolves the matching Chrome driver automatically.

## Run

From the repository root:

```powershell
& "Robot Framework\.venv\Scripts\python.exe" -m robot --outputdir "Robot Framework\results" "Robot Framework\tests"
```

The test runs headlessly by default. To see the browser, set `HEADLESS=false`
before running. The login URL and sample credentials can be overridden with
`LOGIN_URL`, `VALID_USERNAME`, and `VALID_PASSWORD` environment variables.

Robot Framework writes `log.html`, `report.html`, and `output.xml` to
`Robot Framework\results`.

## Project Structure

```text
Robot Framework/
├── data/
│   └── login_data.json
├── resources/
│   ├── login_page.resource
│   └── variables.py
├── tests/
│   └── login.robot
├── .gitignore
├── README.md
└── requirements.txt
```

The `data` directory holds portable JSON test data. The login-page resource
centralizes selectors and reusable browser actions, while the Python variable
file loads test data and applies environment overrides. The test suite stays
focused on test intent and assertions.
