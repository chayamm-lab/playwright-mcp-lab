from pathlib import Path
from playwright.sync_api import Page, Locator


class AddRemovePage:

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.add_button = page.get_by_role("button", name="Add Element")
        self.count = page.locator("#count")
        self.elements = page.locator(".element")

    def open(self):
        file_path = Path(__file__).resolve().parents[1] / "app" / "add_remove_elements.html"
        self.page.goto(file_path.as_uri())

    def add_element(self):
        self.add_button.click()

    def delete_element(self, element_id: int) -> None:
        row = self.page.locator(f"#element-{element_id}")
        row.get_by_role("button", name="Delete").click()

    def get_element(self, element_id: int) -> Locator:
        return self.page.locator(f"#element-{element_id}")