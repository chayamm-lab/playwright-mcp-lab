import pytest
from playwright.sync_api import expect
from conftest import app
from pages.add_remove_page import AddRemovePage

@pytest.mark.smoke
@pytest.mark.regression
def test_initial_state(app: AddRemovePage):
    expect(app.add_button).to_be_visible()
    expect(app.count).to_have_text("0")
    expect(app.elements).to_have_count(0)

@pytest.mark.smoke
@pytest.mark.regression
def test_add_single_element(app: AddRemovePage):
    app.add_element()
    expect(app.count).to_have_text("1")
    expect(app.elements).to_have_count(1)

@pytest.mark.regression
def test_add_multiple_elements(app: AddRemovePage):
    for i in range(5):
        app.add_element()
        expect(app.count).to_have_text(str(i + 1))
        expect(app.elements).to_have_count(i + 1)

@pytest.mark.smoke
@pytest.mark.regression
def test_delete_middle_element(app: AddRemovePage):
    for _ in range(3):
        app.add_element()

    app.delete_element(2)

    expect(app.count).to_have_text("2")
    expect(app.elements).to_have_count(2)

    expect(app.get_element(1)).to_be_visible()
    expect(app.get_element(2)).to_have_count(0)
    expect(app.get_element(3)).to_be_visible()

@pytest.mark.regression
@pytest.mark.parametrize("initial_count, delete_id", [
    (3, 1),
    (3, 2),
    (3, 3),
    (5, 2),
    (5, 4),
    (1, 1),
], ids=[
    "delete_first_of_three",
    "delete_middle_of_three",
    "delete_last_of_three",
    "delete_second_of_five",
    "delete_fourth_of_five",
    "delete_only_element",
])
def test_delete_specific_element(
    app: AddRemovePage,
    initial_count: int,
    delete_id: int
) -> None:
    for _ in range(initial_count):
        app.add_element()

    app.delete_element(delete_id)

    expect(app.count).to_have_text(str(initial_count - 1))
    expect(app.elements).to_have_count(initial_count - 1)
    expect(app.get_element(delete_id)).to_have_count(0)

    for element_id in range(1, initial_count + 1):
        if element_id != delete_id:
            expect(app.get_element(element_id)).to_be_visible()