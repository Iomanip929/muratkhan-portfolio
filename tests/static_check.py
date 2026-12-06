from pathlib import Path
from bs4 import BeautifulSoup
import json,re,subprocess
root=Path(__file__).resolve().parents[1]; site=root/'site'; soup=BeautifulSoup((site/'index.html').read_text(),'html.parser'); content=json.loads((site/'assets/content.js').read_text().removeprefix('window.PORTFOLIO_CONTENT = ').strip().removesuffix(';')); results=[]
def check(name,ok):
 results.append({'check':name,'status':'PASS' if ok else 'FAIL'}); print(results[-1]['status'],name)
check('All three dictionaries present',set(content)=={'en','kk','ru'})
keys=set(content['en']); check('Dictionary key parity',all(set(d)==keys for d in content.values()))
check('All localized elements and accessibility labels have nonempty strings',all(all(isinstance(d.get(e.get('data-i18n') or e.get('data-i18n-aria')),str) and d.get(e.get('data-i18n') or e.get('data-i18n-aria')).strip() for e in soup.select('[data-i18n],[data-i18n-aria]')) for d in content.values()))
check('Default HTML matches English dictionary',all(e.get_text()==content['en'][e['data-i18n']] for e in soup.select('[data-i18n]')))
check('Navigation anchors resolve to unique sections',all(len(soup.select(a['href']))==1 for a in soup.select('nav a')))
check('Local script and stylesheet references exist',all((site/(e.get('src') or e.get('href'))).is_file() for e in soup.select('script[src],link[rel=stylesheet]')))
check('Single H1, main, labelled nav, language group',len(soup.select('h1'))==1 and len(soup.select('main'))==1 and bool(soup.select_one('nav')['aria-label']) and len(soup.select('fieldset legend'))==1)
check('UTF-8 and English default document language',soup.select_one('meta[charset]')['charset']=='utf-8' and soup.html['lang']=='en')
check('No form and supplied HTTPS GitHub link present',not soup.select('form') and soup.select_one('#contact a')['href']=='https://github.com/Iomanip929')
check('JavaScript syntax valid',all(subprocess.run(['node','--check',str(f)],capture_output=True).returncode==0 for f in (site/'assets').glob('*.js')))
check('All source files total below 200KB',sum(f.stat().st_size for f in site.rglob('*') if f.is_file())<200000)
check('No HTML injection API or third-party runtime references',not re.search(r'innerHTML|document\.write|eval\(', (site/'assets/app.js').read_text()) and all(not re.match(r'https?://',e.get('src') or e.get('href')) for e in soup.select('script[src],link[rel=stylesheet]')))
(root/'evidence'/'static_results.json').write_text(json.dumps(results,indent=2)); assert all(r['status']=='PASS' for r in results)
