from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://jqueryui.com/droppable/")
    page.wait_for_timeout(2000)

    frame = page.frame_locator(".demo-frame")
    frame.locator("#draggable").hover()
    frame.locator("#draggable").drag_to(frame.locator("#droppable"))

    time.sleep(3)
    browser.close()
