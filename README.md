# Playwright MCP Lab

[![Playwright Automation Tests](https://github.com/chayamm-lab/playwright-mcp-lab/actions/workflows/playwright-tests.yml/badge.svg?branch=main)](https://github.com/chayamm-lab/playwright-mcp-lab/actions/workflows/playwright-tests.yml)

This QA project uses Playwright MCP to explore browser behavior and Python, Playwright and pytest to turn reproducible findings into regression tests. It covers a local Add/Remove Elements app and the public [DemoQA Practice Form](https://demoqa.com/automation-practice-form).

## Test coverage

The **30 December 2026 local run** collected 23 tests. **22 passed, 1 xfailed**, with one warning and no unexpected failures. The badge above tracks the separate CI run on `main`.

| Area | Automated checks | Passed | XFAIL |
|---|---|---:|---:|
| [Add/Remove Elements](tests/test_add_remove.py) | Initial state, adding elements and deleting by identity | 10 | 0 |
| [Date picker](tests/test_date_picker.py) | Regular date, leap day, missing leap day and future date selection | 4 | 0 |
| [Subjects](tests/test_subjects.py) | Autocomplete, selective removal and duplicate prevention | 3 | 0 |
| [Picture](tests/test_file_upload.py) | Select, replace, clear, select a text file and confirm a filename | 5 | 0 |
| [Confirmation dialog](tests/test_file_upload.py) | Dismiss the dialog with Close | 0 | 1 |
| **Total** | | **22** | **1** |

The future-date and text-file tests record current UI behavior. The product rules for those inputs remain unconfirmed. The picture confirmation test verifies the exact filename in the Picture row. Server transfer and storage remain unverified.

## Investigations

### [BUG-001 — Incorrect element deletion](docs/BUG-001-delete-wrong-element.md) · Fixed locally

During exploration of [The Internet](https://the-internet.herokuapp.com/add_remove_elements/), clicking Delete removed the first element in all six scenarios. Under the assumption that the clicked element should disappear, two scenarios passed and four failed. The public site's intended behavior was unconfirmed.

The local app reproduced the behavior so the deletion logic could be corrected and retested. Checking the remaining count alone would miss a deletion of the wrong element. The parameterized tests also check which IDs remain.

| Initial count | Deleted ID | Expected remaining IDs |
|---:|---:|---|
| 3 | 1 | 2, 3 |
| 3 | 2 | 1, 3 |
| 3 | 3 | 1, 2 |
| 5 | 2 | 1, 3, 4, 5 |
| 5 | 4 | 1, 2, 3, 5 |
| 1 | 1 | None |

### BUG-002 — State and City inconsistency · Exploratory finding

In six tested State changes, DemoQA refreshed the City options while retaining a city absent from the new list. In one submission, the confirmation showed `Uttar Pradesh Delhi`. No new request was observed after Submit. This finding has no automated test in the 23-test run.

### [BUG-003 — Close leaves the confirmation dialog open](docs/BUG-003-confirmation-close.md) · Open

Playwright Trace Viewer showed a JavaScript exception in the Close click handler, `TypeError: Lr.findDOMNode is not a function`. Playwright MCP reproduced the failure with and without a picture. The underlying cause remains unconfirmed.

The separate `test_close_confirmation_dialog` test tracks the expected failure. The filename check can still report a regression independently.

[Console error](evidence/BUG-003-console-error.png) · [Click log](evidence/BUG-003-click-log.png)

## Project structure

| Path | Responsibility |
|---|---|
| [app/](app/) | Local HTML, CSS and JavaScript app |
| [pages/](pages/) | Page Objects for element operations and the practice form |
| [tests/](tests/) | Automated scenarios and parameterized cases |
| [test_data/files/](test_data/files/) | Synthetic PNG, JPG and text fixtures |
| [docs/](docs/) and [evidence/](evidence/) | Defect reports and selected screenshots |
| [conftest.py](conftest.py) | Shared fixtures and failure screenshots |
| [pytest.ini](pytest.ini) | Markers, browser and reporting configuration |
| [requirements.txt](requirements.txt) | Python dependencies |
| [GitHub Actions workflow](.github/workflows/playwright-tests.yml) | CI execution and report publication |

## Installation on Windows

Install Git, Python and Google Chrome. The local run used Windows 11, Python 3.15.0, Playwright 1.66.1, pytest 9.2.0, pytest-playwright 0.10.0 and pytest-html 4.2.0.

```powershell
git clone https://github.com/chayamm-lab/playwright-mcp-lab.git
Set-Location playwright-mcp-lab
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Local tests use the installed Chrome channel. Once dependencies are installed, the Add/Remove suite can run offline. DemoQA tests require access to the public site. MCP is used for exploration and is optional for pytest execution.

## Running tests

| Scope | PowerShell command |
|---|---|
| Full suite with expected-failure summary | `python -m pytest -rxX` |
| Local app only | `python -m pytest tests/test_add_remove.py` |
| DemoQA only | `python -m pytest tests/test_date_picker.py tests/test_subjects.py tests/test_file_upload.py` |
| Smoke | `python -m pytest -m smoke` |
| Regression | `python -m pytest -m regression` |
| Regression excluding smoke | `python -m pytest -m "regression and not smoke"` |
| Deletion checks | `python -m pytest -k delete` |
| List collected tests | `python -m pytest --collect-only` |

## Reporting and debugging

Open the self-contained HTML report after a local run. The pytest hook embeds a screenshot on test failure when a browser page is available.

```powershell
Start-Process .\reports\report.html
```

To investigate BUG-003, run the isolated test with the expected-failure marker disabled. While the defect persists, this diagnostic run should fail at the visibility assertion.

```powershell
python -m pytest tests/test_file_upload.py::test_close_confirmation_dialog --runxfail --tracing=on
```

Inspect the trace under `test-results/` in Playwright Trace Viewer. Compare the Close action, console exception and dialog visibility. Keep raw traces local.

## Continuous integration

[GitHub Actions](https://github.com/chayamm-lab/playwright-mcp-lab/actions) runs on pushes to `main`, pull requests targeting `main` and manual dispatch. The workflow installs Python 3.15 and Chromium on Ubuntu, then runs pytest headlessly with local `addopts` cleared. The report upload step runs even after test failure and retains the `playwright-html-report` artifact for 14 days.

The previously verified CI run covered the original 10 local tests. Check the pull request run for the expanded suite.

## Next steps

- Verify the expanded suite on CI and investigate unexpected failures.
- Retest BUG-003 after an upstream fix and review the expected-failure marker.
- Extend accessibility and cross-browser coverage.
