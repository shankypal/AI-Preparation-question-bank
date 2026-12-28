from pathlib import Path
from collections import Counter,defaultdict
import re,json,csv,html,zipfile
p=Path(__file__).resolve().parent
def read(f):return (p/f).read_text(encoding='utf-8-sig')
def data(f):return json.loads(read(f+'.json'))
def save(f,s): (p/f).write_text(s,encoding='utf8')
def table(f,head,rows):
 with (p/f).open('w',encoding='utf-8-sig',newline='') as w:
  writer=csv.writer(w)
  writer.writerow(head)
  writer.writerows(rows)
units,questions=data('review_data')
index={x['id']:x for x in questions}
cards=data('cards')
tools=data('tool_cards')
refs=data('references')
sy=read('edition/AI-Master-Syllabus.md')
names=dict(re.findall(r'^## (\d+)\. (.+)$',sy,re.M))
areas=['Generative AI']*3+['Prompt engineering']+['RAG']*2+['Agentic AI']*2+['Fine-tuning','LLMOps','Python','Frameworks','Security','LLMOps','LLMOps','AI system design','AI system design']
labels={'D':'Direct evidence','P':'Partial','G':'Focused gap'}
counts=defaultdict(Counter)
priority=defaultdict(Counter)
topics=defaultdict(list)
for u in units:topics[u['group']].append(u)
rows=[]
md=['# Additional interview rounds','Use the original IDs with question_index.csv. References point to related questions in the original lesson, including adjacent material where coverage was missing. Each round has an answer and a second task for a stronger candidate. See worked.md for five numerical or implementation drills.']
e=html.escape
sections=[]
def field(s):return '<p>'+e(s)+'</p>'
for c in cards:
 g=c['group']
 d=g.split('.')[0]
 area=areas[int(d)-1]
 focus,why=c['gap'].split('. ',1)
 title=topics[g][0]['title']
 evidence=c['ref'].split()
 assert all(x in index for x in evidence)
 title=g+' · '+title
 md+=['## '+title,'**Original lesson references** '+c['ref'],'**'+c['q']+'**',c['a'],'**Follow-up task** '+c['rubric']]
 s=f'<article data-d="{d}" data-r="{c["rate"]}"><small>{e(area)} / {e(title)}</small><h2>{e(c["q"])}</h2><details><summary>Answer and follow-up</summary>'+field(c['a'])+'<b>Stretch task</b>'+field(c['rubric'])+'<h3>Audit rationale</h3>'+field(c['gap'])
 for u,r in zip(topics[g],c['rate'],strict=True):
  counts[d][r]+=1
  priority[u['priority']][r]+=1
  rows.append([u['key'],area,names[d],u['title'],u['kind'],u['objective'],u['level'],u['priority'],labels[r],c['ref'],focus,why,'A'+g,c['q'],c['a'],c['rubric'],' '.join(t['id'] for t in tools if t['group']==g)])
  s+=field(u['key']+' · '+labels[r]+' · '+u['priority']+' — '+u['objective'])
 s+='<h3>Related original questions</h3>'
 for k in evidence:
  q=index[k]
  s+=field(k+' · '+q['question'])
 s+='</details>'
 for t in tools:
  if t['group']==g:
   md+=['### '+t['id']+' · '+t['name'],'**'+t['q']+'**',t['a']]
   s+='<h3>'+e(t['id']+' · '+t['name'])+'</h3>'+field(t['q'])+'<details><summary>Tool decision</summary>'+field(t['a'])+'</details>'
 sections.append(s+'</article>')
assert len(rows)==len(set(row[0] for row in rows))==272 and len(cards)==85
assert len(set(x['q'] for x in cards+tools))==111
assert all(t['group'] in topics for t in tools)
table('gap_analysis.csv',['ID','Area','Domain','Lesson','Type','Original objective','Difficulty','Interview importance','Baseline','Related original IDs (lesson)','Missing or deeper topic','Why it matters','Round','Question to add','Spoken answer','Required answer depth / follow-up','Tool rounds'],rows)
save('Supplement.md','\n\n'.join(md)+'\n')
catalog=[]
for d,section in re.findall(r'^## (\d+)\. [^\n]+\n(.*?)(?=^## |\Z)',sy,re.S|re.M):
 for kind,listing in re.findall(r'^\*\*(Frameworks and libraries|Tools and technologies)\*\* — (.+)$',section,re.M):
  for name in listing.split(', '):
   pattern=re.compile(r'(?<!\w)'+re.escape(name.strip().rstrip('.'))+r'(?!\w)',re.I)
   hits=[q['id'] for q in questions if pattern.search(q['question']+' '+q['answer'])]
   new=[t.get('id','Round '+t['group']) for t in cards+tools if pattern.search(t.get('name','')+' '+t['q']+' '+t['a'])]
   catalog.append([d,kind,name,len(hits),' '.join(hits[:6]),' '.join(new)])
table('tool_inventory.csv',['Domain','Category','Syllabus wording','Literal hits in original blocks','Example IDs only','Supplement references'],catalog)
print(len(catalog),priority)
out=read('intro.md')+'\n\n|Domain|Area|Direct|Partial|Gap|\n|---|---|---:|---:|---:|\n'
for i,a in enumerate(areas,1):
 d=str(i)
 out+=f'|{d}. {names[d]}|{a}|'+''.join(str(counts[d][r])+'|' for r in 'DPG')+'\n'
out+='\n|Importance|Direct|Partial|Gap|\n|---|---:|---:|---:|\n'
for key in ['Critical','High','Medium']:
 out+='|'+key+'|'+''.join(str(priority[key][r])+'|' for r in 'DPG')+'\n'
out+='\n'+read('findings.md')
for i,(t,url) in reversed(list(enumerate(refs,1))):
 out=out.replace('@'+str(i)+'@',f'[{t}]({url})')
assert not re.search(r'@\d+@',out)
save('REPORT.md',out)
opts=''.join(f'<option value="{d}">{d}. {e(n)}</option>' for d,n in names.items())
save('Review.html',read('layout.txt').replace('OPTIONS',opts).replace('CONTENT',''.join(sections)))
with zipfile.ZipFile(p.parent/'AI-Audit-Kit.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in p.rglob('*'):
  rel=f.relative_to(p)
  if not f.is_file() or any(x.startswith('.') or x in ['node_modules','__pycache__'] for x in rel.parts):continue
  if f.name=='more_tests.txt': continue
  if rel.parts[0] in ['lab','edition'] or f.suffix in ['.csv','.html','.md'] and f.name not in ['intro.md','findings.md']:
   z.write(f,rel.as_posix())
with zipfile.ZipFile(p.parent/'AI-Audit-Kit.zip') as z:assert not z.testzip();print(len(z.namelist()))
