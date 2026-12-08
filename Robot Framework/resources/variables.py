import json
import os
from pathlib import Path

from selenium.webdriver.chrome.options import Options


def get_variables():
    """Load reusable test data and browser settings for Robot Framework."""
    data_path = Path(__file__).resolve().parents[1] / "data" / "login_data.json"
    with data_path.open(encoding="utf-8") as data_file:
        test_data = json.load(data_file)

    options = Options()
    headless = os.getenv("HEADLESS", "true").strip().lower() not in {
        "0",
        "false",
        "no",
    }

    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1440,1000")

    return {
        "LOGIN_URL": os.getenv(
            "LOGIN_URL",
            test_data["login_url"],
        ),
        "VALID_LOGIN": {
            "username": os.getenv(
                "VALID_USERNAME",
                test_data["valid_login"]["username"],
            ),
            "password": os.getenv(
                "VALID_PASSWORD",
                test_data["valid_login"]["password"],
            ),
        },
        "CHROME_OPTIONS": options,
    }
