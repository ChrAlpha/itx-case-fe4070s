import shutil
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('work')
path=Path('export/FE4070S.html').resolve().as_uri()
results=[]
def check(width,height,gl):
    browser=p.chromium.launch(executable_path=shutil.which('chromium') or shutil.which('chromium-browser'),headless=True,args=(['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'] if gl else ['--disable-webgl']))
    page=browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1,has_touch=width<600,is_mobile=width<600)
    warns=[];exceptions=[];outs=[]
    def con(msg):
        if msg.type in ['warning','error']:
            warns.append(msg.text[:300]);print(msg.text[:300],flush=True)
    page.on('console',con)
    page.on('pageerror',lambda err:exceptions.append(str(err)))
    page.on('request',lambda req:outs.append(req.url[:200]) if req.url.startswith('http') else None)
    page.set_default_timeout(8000)
    page.goto(path,wait_until='load',timeout=20000)
    page.wait_for_function("document.querySelector('#hint').textContent.length > 0")
    if gl:page.wait_for_function("document.querySelector('#model').dataset.groups === '98'")
    def snap(tag,full=True):
        page.screenshot(path=str(out/('test'+str(width)+'-'+tag+'.png')),full_page=full)
    snap('main')
    print('loaded',width,gl,page.locator('#hint').inner_text(),exceptions,flush=True)
    assert page.locator('#metric').inner_text().strip().endswith('7.77 L')
    assert page.locator('#model').get_attribute('data-groups')=='98' if gl else not page.locator('#rotate').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth')<=width+1
    for i,c in enumerate(('D77','F59','S56','D77-vertical')):
        if i<3:page.click('[data-id="'+c+'"]')
        else:
            page.click('[data-id="D77"]')
            page.click('#standing')
        for view in [0,1,2]:
            page.click(f'[data-pic="{view}"]')
            page.wait_for_function('document.getElementById("photo").complete && document.getElementById("photo").naturalWidth>0')
        assert page.locator('#liters').inner_text().strip()==['7.77 L','5.93 L','5.59 L','8.49 L'][i]
        if gl:
            page.click('#rotate')
            assert page.locator('#model').get_attribute('data-groups')==['98','90','77','103'][i]
            if width>1000:snap(c+'-3d',False)
            page.click('#hide');page.click('#air')
            assert page.locator('#air').get_attribute('aria-pressed')=='true'
            if width>1000:snap(c+'-zone',False)
            page.locator('#explode').evaluate("el=>{el.value=75;el.dispatchEvent(new Event('input'))}")
            if width>1000 or c=='F59':snap(c+'-exp',False)
            page.click('#home');assert page.locator('#explode').input_value()=='0'
            assert page.locator('#hide').get_attribute('aria-pressed')=='false'
            page.click('[data-pic="0"]')
            if width>600:
                bb=page.locator('#model').bounding_box();x=bb['x']+bb['width']*.45;y=bb['y']+bb['height']*.45
                page.mouse.move(x,y);page.mouse.down();page.mouse.move(x+90,y-60,steps=5);page.mouse.up();page.mouse.wheel(0,-45)
                assert not page.locator('#photo').is_visible()
            else:
                page.locator('#model').tap()
                assert not page.locator('#photo').is_visible()
    page.click('#standing');assert page.locator('#liters').inner_text().strip()=='7.77 L'
    page.locator('#type').select_option('151.5')
    assert '8.61 L' in page.locator('#metric').inner_text()
    page.locator('#type').select_option('154.5')
    assert '8.77 L' in page.locator('#metric').inner_text(),page.locator('#metric').inner_text()
    page.locator('#h').evaluate("el=>{el.value=140;el.dispatchEvent(new Event('input'))}")
    assert '153 mm' in page.locator('#metric').inner_text()
    page.locator('summary').click()
    assert page.evaluate('document.documentElement.scrollWidth')<=width+1
    print('verified',width,gl,exceptions,outs,flush=True)
    assert not outs and not exceptions
    results.append({'viewport':[width,height],'gl':gl,'groups':[98,90,77,103] if gl else [],'exceptions':exceptions,'network_requests':outs,'static_views':12,'calculator_scenarios':4,'source_links':page.locator('#sources a').count()})
    browser.close()
with sync_playwright() as p:
    check(1440,920,True)
    check(390,844,True)
    check(1152,800,False)
Path('work/browser.json').write_text(json.dumps(results,indent=2))
