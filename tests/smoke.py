from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
<<<<<<< HEAD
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
    with page.expect_download() as download_info:
        page.click("#save")
    download_info.value.save_as("/tmp/ogds-example.html")
    browser.close()

=======
 b=pw.chromium.launch()
 p=b.new_page();p.on('pageerror',lambda e:print('PAGEERROR',e));p.on('pageerror',lambda e:print(e));p.goto(__import__('pathlib').Path('index.html').resolve().as_uri())
 p.wait_for_selector('iframe')
 p.frames[1].wait_for_selector('summary')
 f=p.frames[1];print(f.locator('summary').first.evaluate('e=>getComputedStyle(e).backgroundColor'))
 p.locator('#color').fill('#aaffcc');assert '#aaffcc' in f.locator('style').text_content()
 p.click('#html');p.fill('#code','<h1>Test</h1>');assert f.locator('h1').inner_text()=='Test'
 p.click('#reset');p.click('#phone');assert p.locator('#phone').get_attribute('aria-pressed')=='true'
 with p.expect_download() as d:p.click('#save')
 d.value.save_as('/tmp/out.html')
 p.goto('file:///tmp/out.html');assert p.locator('main').count()==1
>>>>>>> origin/phase-1/ogds-assets
