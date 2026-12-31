import pytest
from playwright.sync_api import expect
from pages.practice_form_page import PracticeFormPage


@pytest.mark.regression
def test_add_single_subject(form: PracticeFormPage) -> None:
    form.add_subject("Maths")

    expect(form.get_subject("Maths")).to_be_visible()
    expect(form.subjects_input).to_have_value("")

@pytest.mark.regression
def test_remove_specific_subject(form: PracticeFormPage) -> None:
    form.add_subject("Maths")
    form.add_subject("English")

    expect(form.get_subject("Maths")).to_be_visible()
    expect(form.get_subject("English")).to_be_visible()

    form.remove_subject("Maths")

    expect(form.get_subject("Maths")).to_have_count(0)
    expect(form.get_subject("English")).to_be_visible()

@pytest.mark.regression
def test_prevent_duplicate_subject(form: PracticeFormPage) -> None:
    form.add_subject("Maths")
    expect(form.get_subject("Maths")).to_have_count(1)

    form.search_subject("Ma")
    expect(form.subjects_log).to_contain_text(
        "0 results available for search term Ma."
    )

    expect(form.get_subject_option("Maths")).to_have_count(0)
    expect(form.get_subject("Maths")).to_have_count(1)

    form.remove_subject("Maths")
    expect(form.get_subject("Maths")).to_have_count(0)
    expect(form.get_subject_option("Maths")).to_be_visible()
    expect(form.get_subject_option("Maths")).to_be_enabled()