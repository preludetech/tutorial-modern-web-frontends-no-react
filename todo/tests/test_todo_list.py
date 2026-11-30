import re

from playwright.sync_api import Page, expect

from todo.models import TodoItem


def test_ticking_an_item_crosses_it_out_and_moves_it_down(page: Page, live_server):
    TodoItem.objects.create(title="Buy milk")
    TodoItem.objects.create(title="Walk the dog")

    page.goto(live_server.url)

    item = page.locator("#todo-list > div").filter(has_text="Buy milk")
    item.get_by_role("checkbox").click()

    expect(item.get_by_text("Buy milk")).to_have_class(re.compile("line-through"))
    expect(page.locator("#todo-list > div").last).to_contain_text("Buy milk")

    page.reload()

    expect(item.get_by_role("checkbox")).to_be_checked()


def test_arrow_shows_and_hides_the_description(page: Page, live_server):
    TodoItem.objects.create(title="Buy milk", description="Full cream")

    page.goto(live_server.url)

    item = page.locator("#todo-list > div").filter(has_text="Buy milk")
    description = item.get_by_text("Full cream")
    expect(description).to_be_hidden()

    item.get_by_role("button").click()
    expect(description).to_be_visible()

    item.get_by_role("button").click()
    expect(description).to_be_hidden()
