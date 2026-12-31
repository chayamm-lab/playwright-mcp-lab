from pages.practice_form_page import PracticeFormPage
import pytest
from playwright.sync_api import Page
from pages.add_remove_page import AddRemovePage
import base64
from pytest_html.extras import png  # pyright: ignore[reportMissingTypeStubs]
from collections.abc import Generator
from pages.alerts_page import AlertsPage

@pytest.fixture
def app(page: Page):
    app = AddRemovePage(page)
    app.open()
    return app

@pytest.fixture
def form(page: Page) -> PracticeFormPage:
    form = PracticeFormPage(page)
    form.open()
    return form

@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(
    item: pytest.Item
) -> Generator[None, pytest.TestReport, pytest.TestReport]:
    report = yield

    if report.when == "call" and report.failed:
        if isinstance(item, pytest.Function):
            page = item.funcargs.get("page")

            if isinstance(page, Page) and not page.is_closed():
                screenshot = page.screenshot()
                image = base64.b64encode(screenshot).decode("ascii")

                extras = getattr(report, "extras", [])
                extras.append(
                    png(image, name="Failure Screenshot")
                )
                setattr(report, "extras", extras)

    return report

@pytest.fixture
def alerts(page: Page) -> AlertsPage:
    alerts = AlertsPage(page)
    alerts.open()
    return alerts

