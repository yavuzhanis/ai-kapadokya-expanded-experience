from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
from bs4 import BeautifulSoup
from urllib.parse import urlparse,unquote
import json, mimetypes, os, base64, re
ROOT=Path(__file__).resolve().parents[1]
files=sorted(ROOT.glob('*.html')); errors=[]; issues=[]; link_errors=[]; local_links=0; features=[]; checks=0
soups={f:BeautifulSoup(f.read_text(),'html.parser') for f in files}
for f,soup in soups.items():
 ids=[e['id'] for e in soup.select('[id]')]
 if len(ids)!=len(set(ids)):link_errors.append((f.name,'duplicate IDs'))
 for node in soup.select('a[href],img[src],script[src],link[href]'):
  v=node.get('href',node.get('src',''));u=urlparse(v)
  if u.scheme or u.netloc:continue
  target=(f.parent/unquote(u.path)) if u.path else f;local_links+=1
  if not target.is_relative_to(ROOT) or not target.is_file():link_errors.append((f.name,v));continue
  if u.fragment and target in soups and not soups[target].find(id=unquote(u.fragment)):link_errors.append((f.name,v))
def uri(path):return 'data:'+str(mimetypes.guess_type(path.name)[0])+';base64,'+base64.b64encode(path.read_bytes()).decode()
def inline(f):
 soup=BeautifulSoup(f.read_text(),'html.parser')
 for l in soup.select('link[rel=stylesheet]'):
  css=(ROOT/l['href']).read_text();css=re.sub(r"url\(['\"]?([^) '\"]+)['\"]?\)",lambda m:'url("'+uri(ROOT/'assets'/m[1])+'")' if (ROOT/'assets'/m[1]).is_file() else m[0],css);t=soup.new_tag('style');t.string=css;l.replace_with(t)
 for i in soup.select('img[src]'):
  if (ROOT/i['src']).is_file():i['src']=uri(ROOT/i['src'])
  elif i.has_attr('data-remote-image'):i['src']='data:image/png;base64,invalid';i['loading']='eager'
 for t in soup.select('script[src]'):
  source=(ROOT/t['src']).read_text();del t['src'];source=source.replace('https://www.kapadokya.edu.tr/MediaUploader/Documents/kun-turkce-2.png','data:image/png;base64,invalid');t.string=source;soup.body.append(t.extract())
 return str(soup)
def capture(page,name,full=False):
 tmp=ROOT/'previews'/f'{name}.png';page.screenshot(path=str(tmp),animations='disabled',full_page=full);Image.open(tmp).convert('RGB').save(tmp.with_suffix('.webp'),quality=85);tmp.unlink()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage']);ctx=b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce');page=ctx.new_page();current='';page.on('pageerror',lambda e:errors.append((current,str(e))))
 for f in files:
  current=f.name; home=f.stem in ['01','02','03','04','index'];page.set_content(inline(f),wait_until='load')
  widths=[320,390,768,1024,1180,1440,1920] if home else [320,1440]
  for w in widths:
   page.set_viewport_size({'width':w,'height':900 if w>=768 else 844});page.evaluate('window.scrollTo(0,0)');checks+=1
   d=page.evaluate('''()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,broken:[...document.images].filter(i=>!i.hidden&&i.complete&&!i.naturalWidth).length})''')
   if d['scroll']>w+1 or d['broken']:issues.append((current,w,d))
   if home and w in [390,1440]:
    capture(page,f.stem+'-'+('mobile' if w==390 else 'desktop'))
    if w==1440 and f.stem!='index':capture(page,f.stem+'-full',True)
  if f.stem in ['01','02','03','04']:
   page.set_viewport_size({'width':390,'height':844});page.evaluate('window.scrollTo(0,0)');t=page.locator('.menu-toggle');t.click();assert t.get_attribute('aria-expanded')=='true';page.keyboard.press('Escape');assert t.get_attribute('aria-expanded')=='false'
   assert page.locator('.session').count()>0;page.locator('button[data-year="2027"]').click();assert 'henüz duyurulmadı' in page.locator('#sessions').inner_text();page.locator('button[data-year="2026"]').click();page.locator('#search').fill('yapay zeka');assert page.locator('.session').count()>0;page.locator('#search').fill('zzzzz');assert page.locator('.session').count()==0;page.locator('#search').fill('')
   for mode in ['ai','pass','network']:
    page.locator(f'[data-open="{mode}"]').click();assert page.locator('dialog').is_visible();page.keyboard.press('Escape');assert not page.locator('dialog').is_visible()
   page.locator('[data-clean]').click();assert not page.locator('.review-bar').is_visible();page.locator('[data-restore]').click();assert page.locator('.review-bar').is_visible();features.append((current,'menu, archive search, dialogs, clean mode'))
  if page.locator('[data-filter-list]').count():
   total=page.locator('.filter-item').count();assert total in [41,134,17],(current,total);page.locator('[data-filter-year]').select_option('2026');n=page.locator('.filter-item:not([hidden])').count();assert 0<n<total;page.locator('[data-filter-search]').fill('zzzzxxx');assert page.locator('.filter-item:not([hidden])').count()==0;page.locator('[data-filter-clear]').click();assert page.locator('.filter-item:not([hidden])').count()==total;features.append((current,f'filter/search/reset {total}'))
  if f.stem=='01-konusmacilar':capture(page,'speakers-desktop')
  if f.stem=='02-program':capture(page,'program-desktop')
  if f.stem=='04-yarismalar':capture(page,'competitions-desktop')
  print(current,flush=True)
 b.close()
report={'pages':len(files),'viewport_checks':checks,'local_link_checks':local_links,'layout_issues':issues,'link_errors':link_errors,'javascript_errors':errors,'features':features,'mode':'inline HTML/CSS/JS; network image failure simulated; actual URL navigation blocked by environment'};(ROOT/'TEST-RESULTS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2))
