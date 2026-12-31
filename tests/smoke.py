from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch()
 p=b.new_page();p.on('pageerror',lambda e:print('PAGEERROR',e));p.on('pageerror',lambda e:print(e));p.goto(__import__('pathlib').Path('index.html').resolve().as_uri())
 p.wait_for_selector('iframe');p.wait_for_selector('#viewport-mode')
 p.frames[1].wait_for_selector('summary')
 f=p.frames[1];print(f.locator('summary').first.evaluate('e=>getComputedStyle(e).backgroundColor'))
 p.locator('#color').fill('#aaffcc');assert '#aaffcc' in f.locator('style').first.text_content()
 p.click('#html');p.fill('#code','<h1>Test</h1>');assert f.locator('h1').inner_text()=='Test'
 p.click('#reset');p.select_option('#viewport-mode','mobile');assert p.locator('iframe').evaluate('e=>getComputedStyle(e).width')=='320px'
 with p.expect_download() as d:p.click('#save')
 d.value.save_as('/tmp/out.html')
 p.goto('file:///tmp/out.html');assert p.locator('main').count()==1


