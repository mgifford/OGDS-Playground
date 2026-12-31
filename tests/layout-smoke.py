from pathlib import Path

from playwright.sync_api import sync_playwright


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto(Path("index.html").resolve().as_uri())
    page.wait_for_selector("#viewport-mode")

    assert page.locator("[role=separator]").count() == 2
    page.locator("[role=separator]").first.focus()
    page.keyboard.press("ArrowRight")

    page.select_option("#viewport-mode", "mobile")
    assert page.locator("iframe").evaluate("e => getComputedStyle(e).width") == "320px"
    page.select_option("#viewport-mode", "tablet")
    assert page.locator("iframe").evaluate("e => getComputedStyle(e).width") == "768px"

    page.select_option("#preview-theme", "dark")
    assert page.locator("iframe").evaluate(
        "e => e.contentDocument.documentElement.dataset.previewTheme"
    ) == "dark"

    page.get_by_role("button", name="Minimize Examples").click()
    assert page.locator(".gallery").evaluate("e => getComputedStyle(e).display") == "none"
    page.get_by_role("button", name="Show Examples").click()
    assert page.locator(".gallery").is_visible()

    page.get_by_role("button", name="Focus preview").first.click()
    assert page.locator(".gallery").evaluate("e => getComputedStyle(e).display") == "none"
    page.get_by_role("button", name="Restore layout").first.click()
    assert page.locator(".gallery").is_visible()

    page.set_viewport_size({"width": 320, "height": 800})
    assert page.locator("body").evaluate("e => e.scrollWidth <= e.clientWidth")
    browser.close()

