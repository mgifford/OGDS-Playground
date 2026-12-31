from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page()
    page.goto(Path("index.html").resolve().as_uri())
    frame = page.frames[1]
    assert page.locator("#gallery-list button").count() == 4
    assert frame.locator("summary").first.count() == 1
    page.locator("#color").fill("#aaffcc")
    assert frame.locator("summary").first.evaluate("e => getComputedStyle(e).backgroundColor") == "rgb(170, 255, 204)"
    page.click("#html")
    page.fill("#code", "<h1>Test</h1>")
    assert frame.locator("h1").inner_text() == "Test"
    page.click("#reset")
    page.click("#phone")
    page.locator("#component-search").fill("definition")
    assert page.locator("#gallery-list button").count() == 1
    page.locator("#gallery-list button").click()
    assert frame.locator("dd").count() == 3
    page.click("#share")
    shared_url = page.locator("#share-url").input_value()
    assert "state=" in shared_url and "example=undefined" not in shared_url
    shared = browser.new_page()
    shared.goto(shared_url)
    shared_frame = shared.frames[1]
    assert shared_frame.locator("dd").count() == 3
    with page.expect_download() as download_info:
        page.click("#save")
    download_info.value.save_as("/tmp/ogds-example.html")
    browser.close()

