from pathlib import Path
import mistune,html
BASE=Path(__file__).resolve().parent
src=(BASE/'inventory.py').read_text()
exec(src[:src.index('save("sources')].replace('ROOT=BASE.parent',"ROOT=BASE/'edition'").replace("questions.append(dict(","questions.append(dict(raw=block,header=lines[j],code=code,"))
units=json.loads(read(BASE/'review_data.json'))[0]
groups={u['group']:u for u in units}
domains=dict(re.findall(r'^## (\d+)\. (.+)$',read(ROOT/'AI-Master-Syllabus.md'),re.M))
md=mistune.create_markdown(plugins=['table'])
out=[]
def add(k,g,title,q,a,meta=''):
 u=groups[g]
 def tag(regex,default):
  m=re.search(regex,meta)
  return m[0] if m else default
 level=tag('Beginner|Intermediate|Advanced|Expert',u['level'])
 weight=tag('Critical|High|Medium',u['priority'])
 a=re.sub(r'\[([^\]]+)\]\((?!https?://)[^)]+\)',r'\1',a)
 body=md(a)
 assert len(re.sub('<[^>]*>','',body).strip())>8 and q.strip(),(k,q,a[:100])
 out.append([k,g,title,q.strip(),body,level,weight])
lookup={
'L':'11 13 32 33 32 34 31 61 21 21 91 91 94 22 22 34 22 24 23 23 24 112 42 72 51'.split(),
'M':list('111122222222222555111135522334'),
'S':list('111221133333322222222333114444'),
'C':list('1222114333111111112221144444'),
'E':list('1113222222222211444444445111'),
'J':list('213533515345'),
'D':list('22323332423223')}
for file,batch in itertools.groupby(questions,key=lambda x:x['source']):
 s=read(ROOT/file)
 headings=dict(re.findall(r'^## (\d+)\. (.+)',s,re.M)[::-1])
 mapping=dict(re.findall(r'^(?:- )?(\d+)(?: • |\. ).*?Syllabus (\d+\.\d+)',s,re.M))
 for x in batch:
  k,c,q,b,h=[x[t] for t in ('id','code','question','raw','header')]
  i=int(re.search(r'\d+',k)[0])
  title=headings.get(str(i),'')
  if c=='B':title=headings[str((i+1)//2)]
  if k.startswith(('AF','ET','SLLM')):title=h.split('·')[-1].strip('# *')
  if k.startswith('AF'):title='Agent frameworks'
  if c=='J':title=['Enterprise RAG','Document QA','Research agents','MCP integration','Customer support','Ticket management','Product catalogue','Healthcare reports','Voice assistant','Coding assistant','Workflow automation','Knowledge management'][i-1]
  meta=h+' '+b.strip().splitlines()[0]
  if c=='B':b='\n'.join(b.splitlines()[4:])
  elif b.strip().startswith('**'+q+'**'):b=b.strip()[len(q)+4:].strip()
  elif b.strip().startswith('*') and not b.strip().startswith('**'):b=b.strip().partition('\n')[2]
  match=re.search(r'Syllabus (\d+\.\d+)',meta)
  if match:g=match[1]
  elif k.startswith('AF'):g='12.3'
  elif c in 'AFPRO':g=mapping[str(i)]
  elif c=='L':
   a=lookup[c][i-1];g=a[:-1]+'.'+a[-1]
  elif c=='B':g='11.'+('1' if i<=18 else '3' if i<=24 or 57<=i<=62 else '2' if i<=34 else '4' if i<=40 or i>62 else '5')
  elif c=='K':g='12.'+('3' if i<=15 else '2' if i<=18 or 24<=i<=30 or i>=39 else '1' if i<=23 else '4')
  elif k.startswith('SLLM'):g='13.1'
  elif k.startswith('ET'):g='14.2'
  else:g=dict(M='8',S='13',C='15',E='14',J='17',D='16')[c]+'.'+lookup[c][i-1]
  add(k,g,title,q,b,meta)
for f in ['cards','tool_cards']:
 for t in json.loads(read(BASE/(f+'.json'))):
  add(t.get('id','X'+t['group']),t['group'],t.get('name','Audit supplement'),t['q'],t['a']+('\n\n**Follow-up** '+t['rubric'] if 'rubric' in t else ''))
assert len(set(r[0] for r in out))==len(out)==2294
out.sort(key=lambda r:list(groups).index(r[1]))
print(Counter(r[5] for r in out),sum('<pre>' in r[4] for r in out),[r[0] for r in out if not r[2]][:8])
payload=json.dumps([domains,{g:u['title'] for g,u in groups.items()},out],ensure_ascii=False).replace('</','<\\/')
(BASE.parent/'AI-Interview-Bank.html').write_text(read(BASE/'shell.txt').replace('PAYLOAD',payload),encoding='utf8')
