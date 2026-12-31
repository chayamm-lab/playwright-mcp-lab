import pytest
from pages.alerts_page import AlertsPage
from time import perf_counter

@pytest.mark.regression
def test_immediate_alert(alerts: AlertsPage) -> None:
    message = alerts.trigger_alert()
    assert message == "You clicked a button"

@pytest.mark.regression
def test_delayed_alert(alerts: AlertsPage) -> None:
    message = alerts.trigger_delayed_alert()
    assert message == "This is a delayed alert"

@pytest.mark.regression
def test_delayed_alert(alerts: AlertsPage) -> None:
    start = perf_counter()

    message = alerts.trigger_delayed_alert()

    elapsed = perf_counter() - start

    assert message == "This alert appeared after 5 seconds"
    assert 4.5 <= elapsed <= 7