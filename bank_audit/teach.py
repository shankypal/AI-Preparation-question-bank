from pathlib import Path
exec((Path(__file__).parent/'combine.py').read_text().split('payload=')[0])
e=html.escape
def plain(b):return ' '.join(html.unescape(re.sub('<[^>]+>',' ',b)).split())
def lines(name):return read(BASE/(name+'.txt')).splitlines()
defs=dict(s.split('|',1) for s in lines('terms'))
manual={s.split('|')[0]:s.split('|')[1:] for s in lines('decoder')+lines('foundations')}
cases={}
for s in lines('teaching-cases'):
 if s.isalpha() and s.isupper():prefix=s;n=0;continue
 n+=1;cases[prefix,n]=s
pat=re.compile(r'(?<![\w-])('+'|'.join(map(re.escape,sorted(defs,key=len,reverse=True)))+r')(?:s)?(?![\w-])',re.I)
canon={k.lower():k for k in defs}
def vocabulary(s):
 seen={}
 for m in pat.finditer(s):
  t=canon[m[1].lower()]
  if t.isupper() and not m[1].isupper():continue
  seen[t]=defs[t]
 return '<div class="words"><h4>Words explained</h4>'+''.join('<p><b>'+e(k)+'</b> — '+e(v)+'</p>' for k,v in seen.items())+'</div>' if seen else ''
simple="""I inspect|I look at
I verify|I check
I identify|I find
I persist|I save
I retain|I keep
I constrain|I limit
I provision|I set up
I deduplicate|I remove duplicates from
I reconstruct|I rebuild
I enforce|I make sure the system follows
I evaluate|I test
I isolate|I separate out
I validate|I check
I replay|I run again using
I pin|I lock down
I propagate|I pass along
I instrument|I add monitoring to
I partition|I divide
I prioritize|I give priority to
I mitigate|I reduce
I restrict|I limit
I compute|I calculate
I examine|I look at
I require|I ask for
I select|I choose
I prefer|I usually choose
I record|I write down
I track|I keep track of
I define|I spell out
I measure|I check
I compare|I compare
I group|I group
I use|I use
I include|I include
I would|I’d
I can|I can
I first|I first
prior to|before
subsequent|later
sufficient|enough
approximately|about
immutable|fixed and unchangeable
transient failures|temporary failures
stale|outdated
held-out|previously unseen
per-tenant|per-customer
downstream services|services called later
synthetic data|artificial examples
latency|response time
concurrent requests|requests running at the same time
concurrently|at the same time
in parallel|at the same time
credentials|access details
malformed|incorrectly formatted
deterministic checks|checks with fixed rules
provenance|source history
untrusted input|input that may be unsafe
observability|visibility into system behavior
side effects|changes outside the program
duplicate writes|saving the same change twice
persisted|saved
retrieve|look up
retrieved passages|passages found by search
exceeds|goes above
schema validation|checking the required data structure
utilization|usage
additional|extra
previously|already
the denominator|the number we divide by
denominator|number we divide by
inspect|check
validate|check
verify|check
compute|calculate
retain|keep
persist|save
permitted|allowed
emit|produce
aggregate score|overall score
canonical|standard
configuration|settings
corpus|document collection
irreversible|permanent
deduplicate|remove duplicates from
sensitive fields|private details
upstream provider|provider we depend on
a bounded|a limited
via|through"""
sub=dict(a.split('|') for a in simple.splitlines())
subpat=re.compile(r'\b('+'|'.join(map(re.escape,sorted(sub,key=len,reverse=True)))+r')\b')
def easy(s):return subpat.sub(lambda m:sub[m[0]],s)
def talk(s):
 return re.sub(r'^(Check|Measure|Track|Record|Compare|Use|Run|Inspect|Test|Start|Keep|Treat|Validate|Verify|Look|Reject|Require|Limit|Store|Separate|Split|Allow|Monitor|Choose|Calculate|Hold|Count|Add|Ask|Prefer|Capture|Preserve|Define|Set|Send|Report|Read|Block|Return|Save|Review|Build|Remove|Create|Apply|Place|Stop|Pass|Give|Test|Estimate|Include|Make|Avoid|Pin|Trace|Log|Collect|Group|Route|Confirm|Rank|Score|Combine|Enforce|Assign|Select|Try|Reserve|Compare|Bind|Protect|Evaluate|Accept|Put|Repeat|Load|Record|Freeze|Match|Map|Replay|Normalize|Find|Decide|Plan|Provide|Restrict|Require|Watch|Analyze|Identify|Expose|Enable|Disable)\b',lambda m:'I’d '+m[0].lower(),easy(s))
def split(s):return re.split(r'(?<=[.!?])\s+(?=[A-Z0-9])',s)
def para(s):return '<p>'+e(s)+'</p>'
def steps(ss):return '<ol>'+''.join('<li>'+e(i)+'</li>' for i in ss if i)+'</ol>'
def titled(s):return '<h4>'+s+'</h4>'
def make(r):
 k,g,t,q,b,l,w=r
 prefix=re.match('[A-Z]+',k)[0];n=int(re.search('[0-9]+',k)[0])
 if prefix=='X':n=(n-1)*5+int(k.split('.')[1])
 if prefix=='AF':prefix='K'
 first,tail=b.split('</p>',1)
 core=plain(first)
 example=cases.get((prefix,n))
 if k in manual:
  lead,*ss,example,speech=manual[k];label='Worked example'
 elif prefix=='J':
  parts=[plain(p.split('</strong>')[-1]) for p in b.split('</p>') if p.strip()]
  assert len(parts)>=6,(k,len(parts))
  lead='Likely cause — '+easy(parts[0])
  ss=['How to check — '+easy(parts[1]),'How to fix it — '+easy(parts[2]),'Another option — '+easy(parts[3]),'What you give up — '+easy(parts[4])]
  example=cases['J',n];label='Project example';speech=easy(parts[5]);tail=''
 elif prefix=='B':
  lead=easy(core.removeprefix('Approach').strip())
  ss=[easy(plain(s)) for s in re.findall('<li>(.*?)</li>',b,re.S)]
  speech=talk(lead)+' '+talk(plain(b.split('Error handling</strong>')[-1].split('</p>')[0]))
  practice=tail[tail.find('Sample input'):].split('Time complexity')[0]
  example=plain(practice).removesuffix('Sample output');label='Input and expected result'
  tail=re.sub(r'<p><strong>Step-by-step.*?</ol>','',tail,flags=re.S)
 else:
  assert example,k
  label='Chapter example' if prefix not in ('X','T') else 'Worked example'
  parts=split(core)
  lead=easy(parts[0])
  ss=[easy(z) for z in parts[1:]]
  speech=' '.join(talk(z) for z in parts)
  if len(parts)>=4 and len(speech)>250 and not re.search(r'\d',core) and parts[-1].startswith(('I ','If ','For example','In practice')):
   speech=' '.join(talk(z) for z in (parts[0],parts[1],parts[-1]))
  if core.startswith('Key interfaces include'):
   lead='The example uses '+t+' through these entry points in code — '+core[23:]
   ss=['Look at the imports to see which parts of '+t+' the program uses.',core,'Try the example with test data. Check what comes back before connecting it to real records.']
   speech='I would start with a small '+t+' example. '+core+' I would check the returned data and error behavior before adding it to a larger application.'
  elif len(ss)<2:
   ss=[lead]+ss
   if len(ss)<2:
    ss+=['For practice — '+example];example=''
   lead=''
  elif len(parts[0])<12:lead=lead+' '+ss[0];ss=ss[1:] if len(ss)>2 else ss
 if not ss: ss=[lead,example]
 words=vocabulary(q+' '+core+' '+speech+' '+example+' '+' '.join(ss)+' '+t)
 content='<div class="lesson">'+(titled('Main idea')+para(lead) if lead else '')+titled('Step by step')+steps(ss)
 if example:content+='<div class="practice">'+titled(label)+para(example)+'</div>'
 content+='<div class="say">'+titled('How I’d say it in an interview')+para(speech)+'</div>'+words
 if tail.strip():content+=titled('Supporting material')+tail
 return content+'</div>'
for r in out:
 old=r[4];r[4]=make(r)
 assert old.count('<pre>')==r[4].count('<pre>'),r[0]
print('terms',len(defs),'answers',len(out),'code',sum(r[4].count('<pre>') for r in out))
shell=read(BASE/'shell.txt').replace('</style>','.lesson{max-width:850px;line-height:1.7}.lesson h4{color:#0c625b;margin:18px 0 5px}.lesson p{margin:4px 0 12px}.lesson li{padding:4px 0 6px 6px}.lesson li::marker{color:#067164;font-weight:bold}.say,.practice,.words{padding:12px 18px;margin:18px 0;border-radius:9px;background:#eff5ff}.say{background:#eaf8f3}.words{font-size:15px;background:#f6f7fa}.lesson div h4{margin-top:0}</style>')
payload=json.dumps([domains,{g:u['title'] for g,u in groups.items()},out],ensure_ascii=False).replace('</','<\\/')
(BASE.parent/'AI-Interview-Bank.html').write_text(shell.replace('PAYLOAD',payload),encoding='utf8')
