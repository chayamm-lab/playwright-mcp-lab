from pathlib import Path
import pytest
from playwright.sync_api import expect
from conftest import form
from pages.practice_form_page import PracticeFormPage
import re

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FILES_DIR = PROJECT_ROOT / "test_data" / "files"

PNG_FILE = FILES_DIR / "student.png"
JPG_FILE = FILES_DIR / "another.jpg"
TXT_FILE = FILES_DIR / "sample.txt"

@pytest.mark.regression
def test_upload_png_picture(form: PracticeFormPage) -> None:
    form.upload_picture(PNG_FILE)

    expect(form.picture_input).to_have_value(
        re.compile(rf"(?:^|[\\/]){re.escape(PNG_FILE.name)}$")
    )

@pytest.mark.regression
def test_replace_uploaded_picture(form: PracticeFormPage) -> None:
    form.upload_picture(PNG_FILE)
    expect(form.picture_input).to_have_value(
        re.compile(rf"(?:^|[\\/]){re.escape(PNG_FILE.name)}$")
    )

    form.upload_picture(JPG_FILE)
    expect(form.picture_input).to_have_value(
        re.compile(rf"(?:^|[\\/]){re.escape(JPG_FILE.name)}$")
    )

    assert form.get_file_count() == 1

@pytest.mark.regression
def test_clear_uploaded_picture(form: PracticeFormPage) -> None:
    form.upload_picture(PNG_FILE)
    assert form.get_file_count() == 1

    form.clear_picture()

    assert form.get_file_count() == 0
    expect(form.picture_input).to_have_value("")

@pytest.mark.regression
def test_select_non_image_file(form: PracticeFormPage) -> None:
    form.upload_picture(TXT_FILE)

    assert form.get_file_count() == 1
    assert form.get_file_type() == "text/plain"
    assert form.is_picture_valid()

@pytest.mark.regression
def test_picture_submission_confirmation(form: PracticeFormPage) -> None:
    form.fill_required_fields("Test", "Student", "1234567890")
    form.upload_picture(PNG_FILE)
    form.submit_form()

    expect(form.confirmation_dialog).to_be_visible()
    expect(form.confirmation_table).to_be_visible()
    expect(form.get_confirmation_value("Picture")).to_have_text(
        PNG_FILE.name
    )

@pytest.mark.regression
@pytest.mark.xfail(
    reason="BUG-003: Close button fails to dismiss confirmation dialog",
    strict=True
)
def test_close_confirmation_dialog(form: PracticeFormPage) -> None:
    form.fill_required_fields("Test", "Student", "1234567890")
    form.submit_form()

    expect(form.confirmation_dialog).to_be_visible()

    form.close_confirmation()

    expect(form.confirmation_dialog).to_be_hidden()