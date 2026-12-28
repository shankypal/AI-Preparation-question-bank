"""Build a standalone static site locally. No upload or external dependencies."""
from pathlib import Path
import re, json, zipfile
root=Path(__file__).resolve().parents[1]
page=(root/'AI-Interview-Bank.html').read_text(encoding='utf-8')
def replace(old,new):
 global page
 assert page.count(old)==1,old
 page=page.replace(old,new)
replace('<title>AI Engineering · Interview bank</title>',"""<title>AI Engineering Interview Bank · 2,294 Practice Questions</title>
<meta name="description" content="Practice AI engineering interviews with searchable questions, examples, mock interviews and a personal revision dashboard across 17 domains.">
<meta name="theme-color" content="#112443">
<meta name="referrer" content="no-referrer">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'%3E%3Crect width='48' height='48' rx='10' fill='%23112443'/%3E%3Cpath d='M11 14h26M11 24h19M11 34h12' stroke='%237ee6cb' stroke-width='4'/%3E%3C/svg%3E">""")
replace('</style><header>',"""button:focus-visible,summary:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid #078477;outline-offset:3px}
@media(max-width:600px){main{padding:14px 10px}.tabs button,.actions button{flex:1 1 auto;min-height:44px}nav select,#g,#d{flex:1 1 100%;width:100%}article{padding:4px 12px}summary{padding-left:12px;overflow-wrap:anywhere}#metrics progress{flex-basis:100%}#mock{padding:12px}#mock h2{font-size:20px;overflow-wrap:anywhere}}
</style><body><noscript>Enable JavaScript to search the question bank and use the study tools.</noscript><header>""")
replace('</script></html>','</script></body></html>')
replace('Progress saves automatically in this browser. Keep this file in the same location. Export a backup before moving it, changing browsers or clearing browser data.', 'Your progress stays in this browser for this site. No sign-in or cloud sync. Export a backup before changing devices, switching sites or clearing browser data. To bring progress from the offline edition, export it there and restore it here.')
replace("let tmp=document.createElement('div'),index=", """const entities={amp:"&",lt:"<",gt:">",quot:String.fromCharCode(34),"#39":String.fromCharCode(39),"#x27":String.fromCharCode(39),nbsp:" "};const index=""")
replace('tmp.innerHTML=b;','const text=b.replace(/<[^>]*>/g," ").replace(/&(amp|lt|gt|quot|#39|#x27|nbsp);/g,(_,k)=>entities[k]).replace(/\\s+/g," ");')
replace('tmp.textContent','text')
replace('AI ENGINEERING   /   AUDITED EDITION','AI ENGINEERING   /   STUDY EDITION')
replace('Questions are grouped by primary syllabus lesson.', 'These practice answers include automated edits and shared chapter examples. Verify version-specific details before using code in a real project. Questions are grouped by primary syllabus lesson.')
d,g,r=json.JSONDecoder().raw_decode(page.split('const [domains,groups,rows]=')[1])[0]
assert (len(d),len(g),len(r),len(set(x[0] for x in r)))==(17,85,2294,2294)
assert all('How I’d say' in x[4] for x in r)
assert not re.search(r'file:///|[a-z]:[\\/]+Users[\\/]|/home/DELL|sk-[A-Za-z0-9]{24,}|AKIA[A-Z0-9]{16}|ghp_\w{25,}',page,re.I)
assert not re.search('<(?:script|img|iframe|link)\\b[^>]*?(?:src|href)=["\\x27]?(?!data:)https?://',page,re.I)
site=root/'public'
site.mkdir(exist_ok=True)
assert not {f.name for f in site.iterdir()}-{'index.html'}
for dest in (root,site):
 (dest/'index.html').write_bytes(page.encode('utf-8'))
with zipfile.ZipFile(root/'AI-Interview-Site.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.write(site/'index.html','index.html')
with zipfile.ZipFile(root/'AI-Interview-Site.zip') as z:
 assert z.namelist()==['index.html'] and z.read('index.html')==page.encode()
print('Static page and archive ready')
