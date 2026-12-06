from pathlib import Path
from playwright.sync_api import sync_playwright
import os, subprocess, sys, time, json
root=Path(__file__).resolve().parents[1]
server=subprocess.Popen([sys.executable,'-m','http.server','8765','--bind','127.0.0.1','--directory',str(root/'site')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
results=[]
def check(id,desc,fn):
    try:
        v=fn(); assert v is not False
        results.append({'id':id,'status':'PASS','observed':desc})
    except Exception as e: results.append({'id':id,'status':'FAIL','observed':str(e) or desc})
try:
    time.sleep(.5)
    with sync_playwright() as pw:
        path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium')
        b=pw.chromium.launch(executable_path=path if Path(path).exists() else None,headless=True,args=['--no-sandbox'])
        p=b.new_page(viewport={'width':1440,'height':900}); errors=[]; p.on('pageerror',lambda e:errors.append(str(e)))
        url='http://127.0.0.1:8765/'; p.goto(url)
        def anchors():
            ids=p.locator('nav a').evaluate_all('(els)=>els.map(e=>e.hash)'); assert len(ids)==7
            for x in ids: p.locator(f'nav a[href="{x}"]').click(); assert p.evaluate('location.hash')==x and p.locator(x).is_visible()
        check('TC-01','Seven navigation anchors open existing sections; education and learning visible.',anchors)
        check('TC-02','Two project cards and three achievements present.',lambda: p.locator('#projects article').count()==2 and p.locator('#activities .awards li').count()==3)
        check('TC-03','Contact link points to supplied GitHub; privacy statement present (external access not verified).',lambda: p.locator('#contact a').get_attribute('href')=='https://github.com/Iomanip929' and p.locator('#contact .privacy').is_visible())
        for id,lang,expected in [('TC-04','en','Education'),('TC-05','kk','Білім'),('TC-06','ru','Образование')]:
            def switch(lang=lang,expected=expected):
                p.locator('nav a[href="#projects"]').click(); p.locator(f'[data-lang="{lang}"]').click()
                assert p.locator('html').get_attribute('lang')==lang and p.locator('#education h2').inner_text()==expected
                assert p.evaluate('location.hash')=='#projects'
                assert p.locator(f'[data-lang="{lang}"]').get_attribute('aria-pressed')=='true'
                assert p.evaluate('document.title===window.PORTFOLIO_CONTENT[document.documentElement.lang].title')
                assert p.evaluate('Array.from(document.querySelectorAll("[data-i18n]")).every(e=>e.textContent===window.PORTFOLIO_CONTENT[document.documentElement.lang][e.dataset.i18n])')
            check(id,f'{lang}: translated text, title, active language and anchor verified.',switch)
        check('TC-07','Russian language retained on reload.',lambda:(p.reload(),p.locator('html').get_attribute('lang')=='ru')[1])
        def fallback():
            p.evaluate('localStorage.setItem("muratkhan-portfolio-language","xx")'); p.reload(); assert p.locator('html').get_attribute('lang')=='en'
            q=b.new_page(); q.add_init_script('Object.defineProperty(window,"localStorage",{get(){throw new Error("blocked")}})'); q.goto(url); q.locator('[data-lang="kk"]').click(); assert q.locator('html').get_attribute('lang')=='kk'; q.close()
        check('TC-08','Invalid language defaults to English; blocked storage still permits switching.',fallback)
        def layout(widths):
            for w in widths:
                p.set_viewport_size({'width':w,'height':900})
                for lang in ['en','kk','ru']:
                    p.locator(f'[data-lang="{lang}"]').click(); assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,lang)
        check('TC-09','No horizontal overflow at 360px in all three languages.',lambda:layout([360]))
        check('TC-10','No horizontal overflow at 768px and 1440px in all three languages.',lambda:layout([768,1440]))
        def keyboard():
            p.goto(url); p.keyboard.press('Tab'); assert p.locator(':focus').get_attribute('href')=='#main'; p.keyboard.press('Enter'); assert p.locator(':focus').get_attribute('id')=='main'
            p.locator('[data-lang="en"]').focus(); p.keyboard.press('Tab'); assert p.locator(':focus').get_attribute('data-lang')=='kk'; assert p.locator(':focus').evaluate('e=>getComputedStyle(e).outlineStyle')=='solid'; p.keyboard.press('Enter'); assert p.locator('html').get_attribute('lang')=='kk'
        check('TC-11','Keyboard skip link, language focus outline and Enter activation verified.',keyboard)
        check('TC-12a','Basic semantic landmarks, one H1, named navigation and labelled language group present (not full accessibility audit).',lambda: p.locator('main').count()==1 and p.locator('h1').count()==1 and bool(p.locator('nav').get_attribute('aria-label')) and p.locator('fieldset legend').count()==1)
        check('TC-14','Static files below 200 KB; no runtime dependencies or JavaScript page errors in tested flows.',lambda:sum(x.stat().st_size for x in (root/'site').rglob('*') if x.is_file())<200000 and not errors)
        check('TC-15','Documentation, diagrams and separated translation/style/controller files exist.',lambda:all((root/x).exists() for x in ['README.md','AGENTS.md','diagrams/sequence.mmd','diagrams/components.mmd','site/assets/content.js','site/assets/style.css','site/assets/app.js']))
        check('TC-18','No form present; contact uses GitHub link (form tests not applicable).',lambda:p.locator('form').count()==0)
        q=b.new_page(java_script_enabled=False); q.goto(url); check('EX-01','English HTML and navigation remain visible with JavaScript disabled.',lambda:q.locator('h1').inner_text()=='Hi, I’m Muratkhan.' and q.locator('nav a').count()==7); q.close()
        for lang in ['en','kk','ru']:
            for w in [1440,360]:
                p.set_viewport_size({'width':w,'height':900}); p.goto(url); p.locator(f'[data-lang="{lang}"]').click(); p.evaluate('scrollTo(0,0)'); p.screenshot(path=str(root/'evidence'/f'local-{lang}-{w}.png'),full_page=True)
        b.close()
finally:
    server.terminate()
    (root/'evidence'/'automated_results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
    for r in results: print(r['id'],r['status'],r['observed'])
