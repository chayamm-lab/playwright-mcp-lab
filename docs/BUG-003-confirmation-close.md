# BUG-003 — Confirmation dialog fails to close

## General Information

| Property | Details |
|---|---|
| Application | DemoQA Practice Form |
| Component | Confirmation Dialog |
| Type | Functional / JavaScript Error |
| Severity | Major (suggested) |
| Priority | High (suggested) |
| Status | Open |
| Date | 30 December 2026 |
| Environment | Windows 11, Chromium |
| Reproducibility | 2/2 MCP scenarios |

## Description

Clicking the Close button in the submission confirmation
dialog triggers a JavaScript exception and leaves the
dialog visible.

The defect occurs with and without a selected picture.

## Steps to Reproduce

1. Navigate to https://demoqa.com/automation-practice-form
2. Enter valid mandatory fields.
3. Click Submit.
4. Verify that the confirmation dialog appears.
5. Click Close.
6. Observe the dialog and browser console.

## Test Data

| Field | Value |
|---|---|
| First Name | Test |
| Last Name | Student |
| Gender | Female |
| Mobile | 1234567890 |

## Expected Result

The confirmation dialog closes successfully and the
user can interact with the underlying form.

## Actual Result

The confirmation dialog remains visible after clicking
Close. A JavaScript exception occurs.

## Console Error

    TypeError: Lr.findDOMNode is not a function
    at onClick (index-D_rDx8ml.js:36:57250)

## Investigation

The defect was reproduced using:

- Playwright Python automation
- Playwright Trace Viewer analysis
- Playwright MCP exploratory testing

Both MCP scenarios produced the same exception.

## Impact

Users cannot dismiss the confirmation dialog using
the Close button.

## Root Cause

The click handler attempts to invoke an unavailable
findDOMNode function.

The underlying implementation cause remains unconfirmed.

## Evidence

### JavaScript Console Error

![Console Error](../evidence/BUG-003-console-error.png)

### Playwright Click Log

![Click Log](../evidence/BUG-003-click-log.png)

## Automated Regression Test

- Test file: `tests/test_file_upload.py`
- Test name: `test_close_confirmation_dialog`
- Current status: XFAIL
- Tracking ID: BUG-003