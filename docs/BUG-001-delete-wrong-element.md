# BUG-001 – Clicking Delete on a selected element removes the first element instead

## Bug Details

| Field | Value |
|-------|-------|
| Bug ID | BUG-001 |
| Status | Closed |
| Severity | Critical (simulated business impact) |
| Priority | P1 (simulated business impact) |
| Type | Functional |
| Component | Add/Remove Elements |
| Detected by | Chaya Terner |
| Reported date | 2026-12-23 |

## Environment

- Operating System: Windows 11
- Browser: Google Chrome
- Automation Framework: Playwright 1.66.1
- Language: Python 3.15.0
- Test Runner: Pytest 9.2.0

## Preconditions

- The Add/Remove Elements page is accessible.
- No elements exist initially.

## Steps to Reproduce

1. Open the Add/Remove Elements page.
2. Click the "Add Element" button three times.
3. Click the "Delete" button associated with Element 2.
4. Observe which elements remain on the page.

## Expected Result

- Element 2 should be deleted.
- Element 1 and Element 3 should remain visible.
- The total element count should be 2.

## Actual Result

- Element 1 is deleted.
- Element 2 and Element 3 remain visible.
- The total element count is 2.

## Evidence

### Manual Testing

![Manual testing screenshot](../evidence/BUG-001-before-fix.png)

### Automated Testing

![Automation failure screenshot](../evidence/BUG-001-automation-failure.png)

### Playwright Trace

The Playwright trace was captured and reviewed locally.
It is excluded from version control to prevent exposure
of local environment information.

The trace confirms that the Delete button of Element 2
was clicked, but Element 1 was removed instead.

### Automation Test

- Test name: `test_delete_middle_element`
- Test result: FAILED
- Failed assertion: `expect(app.get_element(1)).to_be_visible()`
- Error message: `Locator expected to be visible`

## Root Cause Analysis

The deleteElement() function uses the CSS selector
`#elements .element:first-child` to identify the element
to remove.

As a result, the first element is always removed,
regardless of which Delete button was clicked.

The counter displays the correct number of remaining
elements because it counts the existing elements
without verifying their identities.

## Recommended Fix

Update the deletion logic to remove the specific element
associated with the clicked Delete button.

## Resolution

The deletion logic was updated to remove the element
associated with the clicked Delete button using
`button.closest(".element").remove()`.

The Add Element button handler was also corrected.

## Verification Results

| Verification | Result |
|-------------|--------|
| Manual Retesting | PASS |
| Automated Retesting | PASS |
| Regression Testing | 4/4 PASS |
| Pass Rate | 100% |

## Closure

- Status: Closed
- Verification Date: 2026-12-23
- Resolution: Fixed
- Automation test modified during fix: No

The original failing test passed after the fix.
All four existing automated tests passed.