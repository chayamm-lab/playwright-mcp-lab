# Playwright MCP Lab

[![Playwright Automation Tests](https://github.com/chayamm-lab/playwright-mcp-lab/actions/workflows/playwright-tests.yml/badge.svg?branch=main)](https://github.com/chayamm-lab/playwright-mcp-lab/actions/workflows/playwright-tests.yml)

An end-to-end QA automation project demonstrating the integration
of AI-assisted exploratory testing with traditional test automation
using Python, Playwright and Pytest.

## Project Overview

This project demonstrates a complete software testing lifecycle,
from exploratory testing and defect investigation to automated
regression testing and defect verification.

The project combines Playwright MCP with a Python-based automation
framework following the Page Object Model (POM) design pattern.

## Project Objectives

- Explore web applications using Playwright MCP.
- Identify and reproduce functional defects.
- Perform Root Cause Analysis (RCA).
- Design automated regression tests.
- Implement reusable Page Objects and Pytest fixtures.
- Generate HTML reports with screenshots on failure.
- Document defects and verify their resolution.

## Testing Workflow

```mermaid
flowchart TD
    A[Exploratory Testing with Playwright MCP]
    B[Defect Identification]
    C[Reproduction and Evidence Collection]
    D[Root Cause Analysis]
    E[Local Application Reproduction]
    F[Automated Test Development]
    G[Bug Fix]
    H[Retesting and Regression Testing]
    I[Reporting and Documentation]

    A --> B --> C --> D --> E --> F --> G --> H --> I
```

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Automation programming language |
| Playwright | Browser automation |
| Playwright MCP | AI-assisted browser exploration |
| Pytest | Test execution and management |
| Pytest-Playwright | Browser fixtures and test integration |
| Pytest-HTML | HTML test reports |
| HTML, CSS, JavaScript | Local application under test |
| Git and GitHub | Version control and collaboration |

## Project Structure

```text
playwright-mcp-lab/
├── app/
│   └── add_remove_elements.html
├── docs/
│   └── BUG-001-delete-wrong-element.md
├── evidence/
│   ├── BUG-001-before-fix.png
│   └── BUG-001-automation-failure.png
├── pages/
│   └── add_remove_page.py
├── tests/
│   └── test_add_remove.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

| Component | Responsibility |
|-----------|----------------|
| app | Local application under test |
| pages | Page Object Model and locators |
| tests | Automated test scenarios |
| docs | Defect reports and investigation findings |
| evidence | Selected testing evidence |
| conftest.py | Shared fixtures and failure screenshot hook |
| pytest.ini | Test execution and reporting configuration |
| requirements.txt | Python dependencies |

## Playwright MCP Investigation

Exploratory testing was performed using Playwright MCP
on the following public testing application:

[The Internet – Add/Remove Elements](https://the-internet.herokuapp.com/add_remove_elements/)

### Investigation Activities

- Browser navigation and accessibility snapshots.
- Dynamic element interaction.
- DOM identity verification.
- Exploratory testing across six scenarios.
- JavaScript inspection and root cause analysis.

### Investigation Findings

Clicking a Delete button consistently removed the first
element in all six observed scenarios.

Under the expected behavior that each button should
remove its associated element:

- 6 scenarios executed.
- 2 scenarios passed.
- 4 scenarios failed.

The intended behavior of the original public application
was not independently confirmed.

A local application was created to reproduce the behavior,
implement automated tests and verify the correction.

## Defect Investigation

### BUG-001 – Incorrect Element Deletion

The local application reproduced a defect in which clicking
Delete on a selected element removed the first element.

The issue was investigated using:

- Manual testing
- Playwright automation
- Browser DevTools
- Playwright Trace Viewer
- Root Cause Analysis

The deletion logic was corrected and verified through
manual retesting and automated regression testing.

**Status:** Closed

[View Bug Report](docs/BUG-001-delete-wrong-element.md)

## Test Coverage

The automation suite contains 10 tests covering dynamic
element creation, deletion and identity verification.

| Test Scenario | Tests | Smoke | Regression |
|---------------|------:|:-----:|:----------:|
| Initial application state | 1 | Yes | Yes |
| Add a single element | 1 | Yes | Yes |
| Add multiple elements | 1 | No | Yes |
| Delete the middle element | 1 | Yes | Yes |
| Parameterized deletion scenarios | 6 | No | Yes |
| **Total** | **10** | **3** | **10** |

### Parameterized Test Scenarios

| Initial Elements | Deleted Element | Expected Remaining Elements |
|------------------|-----------------|-----------------------------|
| 3 | 1 | 2, 3 |
| 3 | 2 | 1, 3 |
| 3 | 3 | 1, 2 |
| 5 | 2 | 1, 3, 4, 5 |
| 5 | 4 | 1, 2, 3, 5 |
| 1 | 1 | None |

Each deletion test verifies the total count, the absence
of the deleted element and the visibility of the remaining
elements.

## Installation

### Prerequisites

- Python (tested with 3.15.0)
- Google Chrome
- Git

The automated tests run against a local HTML application
and do not require an external web server or MCP connection.

### 1. Clone the repository

```powershell
git clone https://github.com/chayamm-lab/playwright-mcp-lab.git
cd playwright-mcp-lab
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

The project is configured to use the installed Google Chrome
browser through the Playwright Chrome channel.

## Running Tests

### Run all tests

```powershell
python -m pytest
```

### Run smoke tests

```powershell
python -m pytest -m smoke
```

### Run regression tests

```powershell
python -m pytest -m regression
```

### Run regression tests excluding smoke tests

```powershell
python -m pytest -m "regression and not smoke"
```

### Run deletion tests

```powershell
python -m pytest -k "delete"
```

### List all collected tests

```powershell
python -m pytest --collect-only
```

## Reporting and Debugging

An HTML report is automatically generated after each test run.

Report location:

`reports/report.html`

Open the report on Windows:

```powershell
Start-Process .\reports\report.html
```

### Reporting Features

- Test execution summary
- Individual test results
- Execution duration
- Assertion failure details
- Embedded screenshots on test failure
- Environment information

A custom Pytest hook captures screenshots when a test
fails during execution and the browser page is available.

### Playwright Trace

To retain traces for failed tests:

```powershell
python -m pytest --tracing=retain-on-failure
```

Trace files are stored in the `test-results` directory.

## Test Results

Latest verified local regression execution after the fix:

| Metric | Result |
|--------|-------:|
| Total tests | 10 |
| Passed | 10 |
| Failed | 0 |
| Errors | 0 |
| Pass rate | 100% |

### Verified Environment

| Component | Version |
|-----------|---------|
| Operating System | Windows 11 |
| Python | 3.15.0 |
| Playwright | 1.66.1 |
| Pytest | 9.2.0 |
| Pytest-Playwright | 0.10.0 |
| Pytest-HTML | 4.2.0 |

## Key Lessons Learned

- Element count assertions alone can miss functional defects.
- Element identity verification improves test reliability.
- Accessibility snapshots support exploratory testing.
- Trace Viewer helps distinguish application defects from
  automation errors.
- Shared fixtures reduce code duplication.
- Parameterization increases coverage while keeping tests
  maintainable.
- AI-generated findings require independent verification.

## Continuous Integration

Automated test execution is implemented using GitHub Actions.

### Workflow Triggers

- Push to the main branch
- Pull requests targeting main
- Manual execution

### CI Environment

| Component | Configuration |
|-----------|---------------|
| Runner | Ubuntu Latest |
| Python | 3.15 |
| Browser | Chromium |
| Execution Mode | Headless |
| Report Format | Self-contained HTML |
| Artifact Retention | 14 days |

### Verified CI Results

- 10 tests passed.
- 0 tests failed.
- 100% pass rate.
- HTML report successfully generated and downloaded.

[View Workflow](.github/workflows/playwright-tests.yml)

[View GitHub Actions](https://github.com/chayamm-lab/playwright-mcp-lab/actions)

## Future Improvements

- Add cross-browser testing.
- Extend accessibility testing.
- Expand negative and edge case coverage.
- Integrate additional Playwright MCP workflows.
- Explore AI-assisted test planning and maintenance.