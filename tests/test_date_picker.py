import pytest
from playwright.sync_api import expect
from conftest import form
from pages.practice_form_page import PracticeFormPage
from datetime import date, timedelta

@pytest.mark.regression
@pytest.mark.parametrize(
    "year, month, day, expected_date",
    [(2025, "March", 15, "15 Mar 2025"),
    (2024, "February", 29, "29 Feb 2024")],
    ids=["regular_date", "leap_year_date"])
def test_select_date(
    form: PracticeFormPage,
    year: int,
    month: str,
    day: int,
    expected_date: str
) -> None:
    form.select_date(year, month, day)

    expect(form.date_input).to_have_value(expected_date)
    expect(form.calendar).to_be_hidden()

@pytest.mark.regression
def test_february_non_leap_year(form: PracticeFormPage) -> None:
    original_date = form.date_input.input_value()

    form.open_calendar_month(2025, "February")

    expect(form.calendar_heading).to_have_text("February 2025")
    expect(form.get_day(28)).to_be_visible()
    expect(form.get_day(29)).to_have_count(0)
    expect(form.date_input).to_have_value(original_date)

@pytest.mark.regression
def test_future_date_of_birth(form: PracticeFormPage) -> None:
    tomorrow = date.today() + timedelta(days=1)
    expected_date = tomorrow.strftime("%d %b %Y")

    form.select_date(
        tomorrow.year,
        tomorrow.strftime("%B"),
        tomorrow.day
    )

    expect(form.date_input).to_have_value(expected_date)
    expect(form.calendar).to_be_hidden()