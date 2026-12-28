import shutil
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('work')
path=Path('export/FE4070S.html').resolve().as_uri()
data=json.loads(Path('export/dimensions.json').read_text())
layouts=[('D77','direct','7.77 L'),('F59','flat','5.93 L'),('S56','sandwich','5.59 L'),('D77-vertical','portrait','8.49 L'),('U78','flex','7.85 L')]
groups=[data[key]['exports']['glb_groups'] for _,key,_ in layouts]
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
    if gl:page.wait_for_function("count=>document.querySelector('#model').dataset.groups===count",arg=str(groups[0]))
    def snap(tag,full=True):
        page.screenshot(path=str(out/('test'+str(width)+'-'+tag+'.png')),full_page=full)
    snap('main')
    print('loaded',width,gl,page.locator('#hint').inner_text(),exceptions,flush=True)
    assert page.locator('#metric').inner_text().strip().endswith('7.77 L')
    assert page.locator('#rotate').is_visible()==gl
    assert page.evaluate('document.documentElement.scrollWidth')<=width+1
    static_views=0
    for (c,_,volume),count in zip(layouts,groups):
        if c=='D77-vertical':
            page.click('[data-id="D77"]')
            page.click('#standing')
        else:page.click('[data-id="'+c+'"]')
        tab=page.locator('.tabs [aria-pressed=true]')
        assert tab.count()==1 and tab.locator('em').inner_text()==volume
        assert page.locator('.barrow.on b').inner_text()==volume
        assert page.locator('#standing').is_visible()==c.startswith('D77')
        assert page.evaluate('document.documentElement.scrollWidth')<=width+1
        for view in [0,1,2]:
            page.click(f'[data-pic="{view}"]')
            page.wait_for_function('document.getElementById("photo").complete && document.getElementById("photo").naturalWidth>0')
            static_views+=1
        if c=='U78':snap(c)
        assert page.locator('#liters').inner_text().strip()==volume
        if gl:
            page.click('#rotate')
            assert page.locator('#model').get_attribute('data-groups')==str(count)
            if width>1000:snap(c+'-3d',False)
            page.click('#hide');page.click('#air')
            assert page.locator('#air').get_attribute('aria-pressed')=='true'
            if width>1000:snap(c+'-zone',False)
            page.locator('#explode').evaluate("el=>{el.value=75;el.dispatchEvent(new Event('input'))}")
            if width>1000 or c in ('F59','U78'):snap(c+'-exp',False)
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
    scenarios=0
    def budget(reach,size,volume):
        nonlocal scenarios
        page.locator('#h').evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input'))}",reach)
        assert page.locator('#metric').inner_text().split()==[size,'mm','/',volume,'L'],page.locator('#metric').inner_text()
        scenarios+=1
    def preset(value,size,volume):
        nonlocal scenarios
        page.locator('#type').select_option(value)
        assert page.locator('#metric').inner_text().split()==[size,'mm','/',volume,'L'],page.locator('#metric').inner_text()
        scenarios+=1
    page.click('[data-id="U78"]');assert '1U' in page.locator('#calc').inner_text()
    preset('135.5','148.5','7.85')
    preset('151.5','164.5','8.69')
    preset('154.5','167.5','8.85')
    budget(125,'148.5','7.85')
    budget(140,'153','8.08')
    page.click('[data-id="D77"]');assert 'SFX' in page.locator('#calc').inner_text()
    preset('135.5','148','7.77')
    preset('151.5','164','8.61')
    preset('154.5','167','8.77')
    budget(140,'153','8.04')
    page.locator('summary').click()
    assert page.evaluate('document.documentElement.scrollWidth')<=width+1
    print('verified',width,gl,exceptions,outs,flush=True)
    assert not outs and not exceptions
    results.append({'viewport':[width,height],'gl':gl,'groups':groups if gl else [],'exceptions':exceptions,'network_requests':outs,'static_views':static_views,'calculator_scenarios':scenarios,'source_links':page.locator('#sources a').count()})
    browser.close()
with sync_playwright() as p:
    check(1440,920,True)
    check(390,844,True)
    check(1152,800,False)
Path('work/browser.json').write_text(json.dumps(results,indent=2))
