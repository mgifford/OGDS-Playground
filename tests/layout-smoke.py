from pathlib import Path

from playwright.sync_api import sync_playwright


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto(Path("index.html").resolve().as_uri())
    page.wait_for_selector("#viewport-mode")
    assert page.locator("#phase6-layout-bar").is_hidden()

    page.locator("[data-id='task-list']").click()
    assert "?example=task-list" in page.url
    assert page.locator("#editor-title").inner_text() == "Task list editor"
    page.go_back()
    page.wait_for_function("new URL(location.href).searchParams.get('example') === null")
    assert page.locator("#editor-title").inner_text() == "Accordion editor"

    page.locator("[data-id='banner']").click()
    assert "?example=banner" in page.url
    assert page.locator("#editor-title").inner_text() == "Official site banner editor"
    page.go_back()
    page.wait_for_function("new URL(location.href).searchParams.get('example') === null")
    assert page.locator("#editor-title").inner_text() == "Accordion editor"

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
    assert "is-collapsed" in page.locator(".gallery").get_attribute("class")
    assert page.locator(".gallery").evaluate("e => e.getBoundingClientRect().width") == 56
    page.locator(".phase6-toggle[aria-label='Show Examples']").click()
    assert page.locator(".gallery").is_visible()

    page.get_by_role("button", name="Focus preview").first.click()
    assert "phase6-focus" in page.locator(".workspace").get_attribute("class")
    assert page.locator(".preview").evaluate("e => e.getBoundingClientRect().width") > 1000
    page.get_by_role("button", name="Restore workspace").first.click()
    assert page.locator(".gallery").is_visible()

    page.get_by_role("button", name="Minimize Live preview").click()
    assert "is-collapsed" in page.locator(".preview").get_attribute("class")
    page.locator(".phase6-toggle[aria-label='Show Live preview']").click()
    page.get_by_role("button", name="Reset widths").click()
    assert page.locator("[role=separator]").first.get_attribute("aria-valuenow") == "260"

    page.set_viewport_size({"width": 320, "height": 800})
    assert page.locator("body").evaluate("e => e.scrollWidth <= e.clientWidth")
    browser.close()



