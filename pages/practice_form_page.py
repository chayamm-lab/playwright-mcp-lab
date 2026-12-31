from profiling.tracing import label

from playwright.sync_api import Page, Locator
from pathlib import Path

class PracticeFormPage:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.date_input = page.locator("#dateOfBirthInput")
        self.calendar = page.get_by_role("dialog", name="Choose Date")
        self.year_select = page.locator(".react-datepicker__year-select")
        self.month_select = page.locator(".react-datepicker__month-select")
        self.calendar_heading = self.calendar.get_by_role("heading")
        self.subjects_container = page.locator("#subjectsContainer")
        self.subjects_input = page.locator("#subjectsInput")
        self.subjects_listbox = self.subjects_container.get_by_role("listbox")
        self.subjects_log = self.subjects_container.get_by_role("log")
        self.picture_input = page.locator("#uploadPicture")
        self.first_name = page.locator("#firstName")
        self.last_name = page.locator("#lastName")
        self.gender_female = page.locator('label[for="gender-radio-2"]')
        self.mobile = page.locator("#userNumber")
        self.submit_button = page.get_by_role("button", name="Submit", exact=True)
        self.confirmation_dialog = page.get_by_role("dialog", name="Thanks for submitting the form", exact=True)
        self.confirmation_table = self.confirmation_dialog.get_by_role("table")
        self.close_button = self.confirmation_dialog.get_by_role("button", name="Close", exact=True)
    
    def open(self) -> None:
        self.page.goto("https://demoqa.com/automation-practice-form")

    def open_calendar_month(self, year: int, month: str) -> None:
        self.date_input.click()
        self.calendar.wait_for(state="visible")

        self.year_select.select_option(label=str(year))
        self.month_select.select_option(label=month)

    def select_date(self, year: int, month: str, day: int) -> None:
        self.open_calendar_month(year, month)
        self.get_day(day).click()

    def get_day(self, day: int) -> Locator:
        return self.calendar.locator(
        f".react-datepicker__day--{day:03d}"
        ":not(.react-datepicker__day--outside-month)"
    )

    def search_subject(self, text: str) -> None:
           self.subjects_input.fill(text)

    def get_subject_option(self, subject: str) -> Locator:
            return self.subjects_listbox.get_by_role(
            "option", name=subject, exact=True)
   
    def get_subject(self, subject: str) -> Locator:
        return self.subjects_container.get_by_role(
        "button", name=f"Remove {subject}", exact=True
    )
    
    def add_subject(self, subject: str) -> None:
        self.search_subject(subject)
        self.get_subject_option(subject).click()

    def remove_subject(self, subject: str) -> None:
        self.get_subject(subject).click()

    def upload_picture(self, file_path: Path) -> None:
        self.picture_input.set_input_files(file_path)

    def get_file_count(self) -> int:
        return self.picture_input.evaluate(
        "element => element.files.length"
    )

    def clear_picture(self) -> None:
        self.picture_input.set_input_files([])

    def get_file_type(self) -> str:
        return self.picture_input.evaluate(
        "element => element.files[0].type"
    )

    def is_picture_valid(self) -> bool:
        return self.picture_input.evaluate(
        "element => element.validity.valid"
    )

    def fill_required_fields(
        self, first_name: str, last_name: str, mobile: str
    ) -> None:
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.gender_female.click()
        self.mobile.fill(mobile)

    def submit_form(self) -> None:
        self.submit_button.click()

    def close_confirmation(self) -> None:
        self.close_button.click()

    def get_confirmation_value(self, label: str) -> Locator:
        row = self.confirmation_table.get_by_role("row").filter(
        has=self.page.get_by_role("cell", name=label, exact=True)
    )

        return row.get_by_role("cell").nth(1)