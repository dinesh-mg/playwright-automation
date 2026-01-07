import pytest
from playwright.sync_api import Page, expect


def test_add_and_complete_todo(page: Page):
    """
    Test adding and completing a todo item in TodoMVC app
    """
    # Step 1: Open the website
    page.goto("https://demo.playwright.dev/todomvc")
    
    # Step 2: Add a todo item "Learn AI testing"
    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill("Learn AI testing")
    todo_input.press("Enter")
    
    # Step 3: Verify the todo is visible
    todo_item = page.get_by_test_id("todo-item")
    expect(todo_item).to_be_visible()
    expect(todo_item).to_contain_text("Learn AI testing")
    
    # Step 4: Mark the todo as completed
    checkbox = page.get_by_role("checkbox", name="Toggle Todo")
    checkbox.check()
    
    # Step 5: Verify completed state
    expect(todo_item).to_have_class("completed")
