from pathlib import Path
import csv,json,re,hashlib,itertools
from collections import Counter
from difflib import SequenceMatcher
BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
def save(name,rows):
    with (BASE/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
def norm(s):
    return ' '.join(re.findall(r'\w+',s.lower()))
def words(s):
    return set(norm(s).split())-set("what which a an is the why are does how would you to in of when for do and it your with on can could should i if or as did this that from".split())
def read(p):
    return p.read_text(encoding="utf-8-sig")
manifest=[];items=[];questions=[]
names=['LLM-Interview-Bank','Prompt-Context-Bank','RAG-Interview-Bank','Agentic-AI-Bank','MCP-A2A-Bank','Fine-Tuning-Bank','LLMOps-MLOps-Bank','Python-Backend-Bank','AI-Frameworks-Bank','AI-Security-Bank','AI-System-Design-Bank','AI-Cloud-Infrastructure-Bank','AI-Evaluation-Monitoring-Bank','AI-Real-World-Projects']
for code,name in zip('L P R A M F O B K S D C E J'.split(),names):
    p=ROOT/(name+'.md')
    s=read(p)
    lines=s.splitlines()
    found=[]
    for j,line in enumerate(lines):
        m=re.match(r'^### (F?\d+\.\d+) (.*)',line)
        if m:
            id,q=m.groups()
            if code=='J':q=q.lstrip('· ')
            elif q.startswith('· '):q=lines[j+2].strip('* ')
            found.append((j,code+id,q))
        if code=='B' and (m:=re.match(r'### (\d+) ·',line)):
            found.append((j,'B'+m[1],lines[j+3]))
        if code=='D' and (m:=re.match(r'\*\*(\d+\.\d+) (.*)\*\*$',line)):
            found.append((j,'D'+m[1],m[2]))
        if code=='S' and line.startswith('### LLM'):
            found.append((j,'S'+line.split(':')[0][4:],lines[j+2].strip('* ')))
        if code=='E' and '# Tool interviews' in s and j>lines.index('# Tool interviews') and (m:=re.match(r'## (\d+)\. ',line)):
            found.append((j,'ET'+m[1],lines[j+2].strip('* ')))
    for h,(j,key,q) in enumerate(found):
        end=found[h+1][0] if h+1<len(found) else len(lines)
        block='\n'.join(lines[j+1:end])
        block=re.split(r'\n#{1,3} ',block)[0]
        plain=re.sub(r'\x60{3}.*?\x60{3}','',block,flags=re.S).replace(q,'')
        plain=re.sub(r'(?m)^\*.*$','',plain).strip()
        questions.append(dict(id=key,source=p.name,line=j+1,question=q,answer_words=len(plain.split()),code_blocks=block.count(chr(96)*3)//2,answer=plain))
    manifest.append(dict(code=code,file=p.name,questions=len(found),words=len(s.split()),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
save("sources.csv",manifest)
save("question_index.csv",[{k:v for k,v in q.items() if k!='answer'} for q in questions])
syllabus=read(ROOT/'AI-Master-Syllabus.md')
for line in syllabus.splitlines():
    if m:=re.match(r'### (\d+\.\d+) (.*?) · (.*?) · (.*)',line): group,title,level,priority=m.groups()
    if m:=re.match(r'- \*\*(\d+\.\d+\.\d+) (.*?)\*\* — (.*)',line):
        key,kind,objective=m.groups()
        items.append(dict(key=key,group=group,title=title,level=level,priority=priority,kind=kind,objective=objective))
assert len(items)==272 and len(set(x['id'] for x in questions))==len(questions)
(BASE/'review_data.json').write_text(json.dumps([items,questions],ensure_ascii=False),encoding='utf8')
pairs=[]
for q in questions:q['tokens']=words(q['question'])
for a,b in itertools.combinations(questions,2):
    u,v=a['tokens'],b['tokens']
    if abs(len(u)-len(v))>max(len(u),len(v))*0.45:continue
    score=len(u&v)/max(len(u|v),1)
    if score<.60 and norm(a['question'])!=norm(b['question']):continue
    pairs.append(dict(left=a['id'],right=b['id'],exact=norm(a['question'])==norm(b['question']),jaccard=round(score,3),question_a=a['question'],question_b=b['question']))
save('overlap_candidates.csv',sorted(pairs,key=lambda r:-r['jaccard']))
print(len(questions),Counter(x['priority'] for x in items),len(pairs),sum(p['exact'] for p in pairs))
print([(m['code'],m['questions']) for m in manifest])
print("empty",[(q['id'],q['question'][:30]) for q in questions if not q['answer'] or not q['question']][:12])
print([(r['left'],r['right'],r['question_a'][:54]) for r in pairs if r['exact']][:16])
