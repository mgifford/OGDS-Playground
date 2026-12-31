from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch()
 p=b.new_page();p.on('pageerror',lambda e:print('PAGEERROR',e));p.on('pageerror',lambda e:print(e));p.goto(__import__('pathlib').Path('index.html').resolve().as_uri())
 p.wait_for_selector('iframe')
 p.frames[1].wait_for_selector('summary')
 f=p.frames[1];print(f.locator('summary').first.evaluate('e=>getComputedStyle(e).backgroundColor'))
 p.locator('#color').fill('#aaffcc');assert f.locator('summary').first.evaluate('e=>getComputedStyle(e).backgroundColor') == 'rgb(170, 255, 204)'
 p.click('#html');p.fill('#code','<h1>Test</h1>');assert f.locator('h1').inner_text()=='Test'
 p.click('#reset');p.click('#phone');p.select_option('select',index=1);assert f.locator('dd').count()==3
 with p.expect_download() as d:p.click('#save')
 d.value.save_as('/tmp/out.html')
 p.goto('file:///tmp/out.html');assert p.locator('dd').count()==3
