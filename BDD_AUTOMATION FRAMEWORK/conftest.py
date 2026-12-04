from dataclasses import dataclass, field
from datetime import datetime
from html import escape
import json
import os
import re
import sys
from pathlib import Path
from typing import Generator, Optional

import pytest
from selenium.common.exceptions import WebDriverException
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver


TEST_DATA_PATH = Path(__file__).parent / "data" / "test_data.json"
FRAMEWORK_ROOT = str(Path(__file__).parent)
FAILURE_RECORDS = pytest.StashKey[dict[str, "FailureRecord"]]()
REPORT_DIRECTORY = pytest.StashKey[Path]()
if FRAMEWORK_ROOT not in sys.path:
    sys.path.insert(0, FRAMEWORK_ROOT)


@dataclass
class FailureRecord:
    phases: list[tuple[str, str]] = field(default_factory=list)
    screenshot: Optional[str] = None
    screenshot_error: Optional[str] = None


def _failure_message(report: pytest.TestReport) -> str:
    crash = getattr(report.longrepr, "reprcrash", None)
    if crash is not None:
        return crash.message
    return f"Test failed during the {report.when} phase; see pytest output for details."


def _capture_failure_screenshot(
    item: pytest.Item, record: FailureRecord, report_directory: Path
) -> None:
    driver = item.funcargs.get("driver")
    if not isinstance(driver, WebDriver):
        record.screenshot_error = "WebDriver fixture was not available."
        return

    screenshot_directory = report_directory / "screenshots"
    screenshot_directory.mkdir(parents=True, exist_ok=True)
    filename = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid).strip("._")
    screenshot_path = screenshot_directory / f"{filename}.png"
    try:
        saved = driver.save_screenshot(str(screenshot_path))
    except WebDriverException as error:
        record.screenshot_error = f"{type(error).__name__}: {error}"
        return

    if saved:
        record.screenshot = f"screenshots/{screenshot_path.name}"
    else:
        record.screenshot_error = "WebDriver did not save the screenshot."


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[None]):
    outcome = yield
    report = outcome.get_result()
    if not report.failed:
        return

    records = item.config.stash.setdefault(FAILURE_RECORDS, {})
    record = records.setdefault(item.nodeid, FailureRecord())
    record.phases.append((report.when, _failure_message(report)))

    if record.screenshot is None and record.screenshot_error is None:
        report_directory = item.config.stash.get(REPORT_DIRECTORY, None)
        if report_directory is None:
            run_id = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
            report_directory = Path(item.config.rootpath) / "test-results" / run_id
            item.config.stash[REPORT_DIRECTORY] = report_directory
        _capture_failure_screenshot(item, record, report_directory)


def pytest_terminal_summary(terminalreporter, exitstatus, config) -> None:
    records = config.stash.get(FAILURE_RECORDS, {})
    if not records:
        return

    report_directory = config.stash[REPORT_DIRECTORY]
    report_directory.mkdir(parents=True, exist_ok=True)
    stats = terminalreporter.stats
    passed_count = len(stats.get("passed", []))
    skipped_count = len(stats.get("skipped", []))
    failed_count = len(records)
    total_count = passed_count + skipped_count + failed_count

    test_summaries = []
    for nodeid, record in sorted(records.items()):
        failure_details = "".join(
            "<li><strong>{}</strong>: {}</li>".format(
                escape(phase), escape(message)
            )
            for phase, message in record.phases
        )
        if record.screenshot:
            screenshot = (
                '<p><a href="{0}">Failure screenshot</a></p>'
                '<img alt="Failure screenshot" src="{0}">'
            ).format(escape(record.screenshot, quote=True))
        else:
            screenshot = (
                "<p>Screenshot unavailable: {}</p>".format(
                    escape(record.screenshot_error or "No WebDriver fixture.")
                )
            )
        test_summaries.append(
            "<section><h2>{}</h2><ul>{}</ul>{}</section>".format(
                escape(nodeid), failure_details, screenshot
            )
        )

    summary = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>BDD failure summary</title>
  <style>
    body {{ font-family: sans-serif; margin: 2rem; }}
    section {{ border-top: 1px solid #ccc; padding: 1rem 0; }}
    img {{ display: block; max-width: 100%; height: auto; margin-top: 1rem; }}
    .failed {{ color: #a00; }}
  </style>
</head>
<body>
  <h1>BDD test summary</h1>
  <p class="failed">Result: FAILED</p>
  <p>Total: {total}; Passed: {passed}; Failed: {failed}; Skipped: {skipped}</p>
  {tests}
</body>
</html>
""".format(
        total=total_count,
        passed=passed_count,
        failed=failed_count,
        skipped=skipped_count,
        tests="".join(test_summaries),
    )
    report_path = report_directory / "summary.html"
    report_path.write_text(summary, encoding="utf-8")
    terminalreporter.write_sep("=", f"Failure report: {report_path}")


@pytest.fixture
def driver() -> Generator[WebDriver, None, None]:
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    if os.getenv("HEADLESS", "true").strip().lower() not in {"0", "false", "no"}:
        options.add_argument("--headless=new")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    browser.set_page_load_timeout(30)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def test_data() -> dict[str, str]:
    with TEST_DATA_PATH.open(encoding="utf-8") as data_file:
        data = json.load(data_file)

    password = os.getenv("RAHULSHETTY_PASSWORD")
    if not password:
        pytest.fail(
            "Set the RAHULSHETTY_PASSWORD environment variable before running this scenario.",
            pytrace=False,
        )

    data["password"] = password
    return data
