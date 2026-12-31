from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={"width": 320, "height": 900})
    page.goto(Path("index.html").resolve().as_uri())
    page.locator("#component-search").focus()
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement.id") == "category"
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement.id") == "reset"
    page.get_by_role("button", name="Accordion").press("Enter")
    page.get_by_role("button", name="HTML", exact=True).press("Enter")
    assert page.locator("#code").get_attribute("aria-label") == "HTML editor for Accordion"
    frame = page.frames[1]
    frame.locator("summary").first.focus()
    frame.locator("summary").first.press("Enter")
    assert frame.locator("details").first.get_attribute("open") is None
    axe_source = Path("node_modules/axe-core/axe.min.js").read_text()
    page.add_script_tag(content=axe_source)
    host_result = page.evaluate("axe.run()")
    print("HOST_AXE", host_result["violations"])
    assert not [v for v in host_result["violations"] if v["id"] not in {"color-contrast"}]
    page.wait_for_timeout(500)
    frame = [candidate for candidate in page.frames if candidate != page.main_frame][-1]
    frame_result = frame.evaluate("(source) => { eval(source); return axe.run(); }", axe_source)
    print("FRAME_AXE", frame_result["violations"])
    assert not [v for v in frame_result["violations"] if v["id"] not in {"color-contrast"}]
    browser.close()

