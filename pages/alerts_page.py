from playwright.sync_api import Page, Dialog


class AlertsPage:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.alert_button = page.locator("#alertButton") 
        self.timer_alert_button = page.locator("#timerAlertButton") 
        self.confirm_button = page.locator("#confirmButton") 
        self.prompt_button = page.locator("#promptButton")

    def open(self) -> None:
        self.page.goto("https://demoqa.com/alerts")

    def trigger_alert(self) -> str:
        messages: list[str] = []

        def handle_dialog(dialog: Dialog) -> None:
            messages.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", handle_dialog)
        self.alert_button.click()

        if not messages:
            raise RuntimeError("Alert did not appear")

        return messages[0]

    def trigger_delayed_alert(self) -> str:
        with self.page.expect_event("dialog", timeout=10000) as dialog_info:
            self.page.once("dialog", lambda dialog: dialog.accept())
            self.timer_alert_button.click()

        return dialog_info.value.message