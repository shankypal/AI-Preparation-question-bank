from pathlib import Path
import shutil, json, re
A=Path(__file__).resolve().parent
R=A.parent
B=A/'edition'
B.mkdir(exist_ok=True)
def read(p):return p.read_text(encoding="utf-8-sig")
def write(p,s):p.write_text(s,encoding='utf8')
items,q=json.loads(read(A/'review_data.json'))
D={e['id']:e for e in q}
for name in 'agent_lab backend_lab cloud_lab design_lab evaluation_lab framework_lab ops_lab protocol_lab rag_lab security_lab tuning_lab project_diagrams'.split():
    for f in (R/name).rglob('*'):
        if f.is_file() and not set(f.parts)&{'node_modules','__pycache__','.git','.venv'} and (f.suffix in {'.py','.md','.json','.yml','.yaml','.tf','.ts','.js','.mjs','.mmd','.prom','.txt'} or f.name in {'Dockerfile','Dockerfile.mcp','.dockerignore'}):
            dest=B/f.relative_to(R)
            dest.parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(f,dest)
for p in [R/'Prompt-Labs.py',R/'LLM-exercises.py',R/'AI-Master-Syllabus.md']:
    shutil.copyfile(p,B/p.name)
files={v['source']:read(R/v['source']) for v in q}
updates={
'R18.2':("Which clauses must survive a 75% reduction in the RAG context?","Preserve the operative condition, exception, numeric threshold, effective date and source span together. Use extractive windows for these fields and summarize background. On matched held-out questions compare exception recall and citation entailment at both budgets. If a mandatory clause no longer fits, abstain or fetch a smaller scoped passage."),
'F5.1':("How can a pairwise reward model reward verbosity rather than helpfulness?","A training set can systematically prefer longer completions. Hold meaning fixed, vary length and swap presentation order. Measure preference flips by annotator and audit high-reward failures. Balance comparisons, re-evaluate against independent humans and monitor divergence from the reference policy during optimization."),
'E15.4':("Can a falling aggregate disparity conceal a worsening subgroup?","Yes. Suppose one subgroup falls from 70 to 60 successes per 100 cases while another rises from 80 to 95. Their pooled rate rises from 75% to 77.5%. Against a fixed 90% reference the aggregate gap shrinks while the first subgroup loses ten points. Report disaggregated rates, sample sizes and uncertainty before rollout."),
'D12.1':("Can 30 replicas safely host 1,200 simultaneous full-length sequences if each has 18 GiB free for KV and each sequence consumes 512 MiB?","Each replica has room for at most 36 sequences before fragmentation, so the fleet holds 1,080. At least 34 replicas are needed for memory alone. Validate headroom, scheduling skew, prefill and decode throughput separately. If only two of three equal zones can be relied on, at least 17 replicas per zone are needed at that theoretical limit."),
'E5.1':("How would you quantify whether a RAG regression comes from the retriever, generator or their interaction?","Evaluate old and new retrievers crossed with old and new generators on identical cases. Hold packing fixed and add a gold-evidence control. A decline only in the new-new combination suggests an interaction. Estimate paired changes by query and audit examples whose inputs exceeded the new template budget.")}
for k,(question,answer) in updates.items():
    row=D[k]
    n=row['source']
    lines=files[n].splitlines()
    j=row['line']-1
    offset=2 if k.startswith("E") else 0
    assert row['question'] in lines[j+offset]
    lines[j+offset]=lines[j+offset].replace(row['question'],question)
    h=j+(2 if k.startswith("D") else 4)
    assert lines[h] in row['answer'] and len(lines[h])>25
    lines[h]=answer
    files[n]='\n'.join(lines)+'\n'
for name,raw in files.items():
    if name.startswith(('AI-System','AI-Real','AI-Cloud')):
        modern="For MCP 2026-07-28, send version and client capabilities per request. The host can call server/discover before tool discovery. Only the legacy 2025-11-25 path uses initialize followed by notifications/initialized. [Profile rules](https://modelcontextprotocol.io/specification/latest/basic/lifecycle)"
        for old in ("A host-managed client initializes a session and discovers permitted tools.","The client initializes a connection, negotiates capabilities and discovers tools."):
            raw=raw.replace(old,modern)
        raw=raw.replace('JSON-RPC initialize, notifications/initialized, tools/list or tools/call over Streamable HTTP','2026-07-28 JSON-RPC with request metadata, optional server/discover then tools/list or tools/call over Streamable HTTP')
        raw=raw.replace("Separate session routing from stateless connector workers.","Separate durable business operations from stateless connector workers. Modern MCP HTTP does not use a protocol session ID.")
        raw=raw.replace("Is an MCP session ID an authorization credential?","Can a legacy MCP session ID or modern request ID authorize a call?")
        raw=raw.replace("Inspect initialized protocol versions and advertised features for the failing client.","Inspect modern request metadata and server capabilities, or the legacy initialization exchange for an older profile.")
        raw=raw.replace("during initialization?","during startup?")
        raw=raw.replace("Exercise initialization,","Exercise both modern request metadata and legacy initialization,")
        raw=raw.replace("The client initializes a session","The legacy client initializes a session")
    if name.startswith('Python-Backend'):
        for n in ('32','62'):
            f=B/'backend_lab'/('p'+n+'.py')
            old=read(f).strip()
            new=read(A/'lab/slow_client.py').strip() if n=='32' else old.replace('commit(fields["op"], fields["value"])','values = {k.decode() if isinstance(k,bytes) else k: v for k,v in fields.items()}\n            commit(values["op"], values["value"])')
            assert old in raw
            raw=raw.replace(old,new)
            write(f,new+'\n')
        raw=raw.replace('Queue capacity two with three immediate events','Four events with a two-slot queue, an immediate sender and a separately blocked sender. Print the verified overload code.').replace('Overflow closes the connection and a stalled send is bounded.','The controlled sender fixture proves overflow. A real network also requires disconnect, cancellation and send-error handling. The fast control and blocked fixture use the same queue capacity.')
    if name.startswith('AI-Frameworks'):
        raw=raw.replace("How would you implement a minimal ","How would you implement a minimal ")
    write(B/name,raw)
lab=B/'evaluation_lab'
p=lab/'evaluate.py'
s=read(p).replace('"p_at_3": hits / k, "r_at_3":','f"p_at_{k}": hits / k, f"r_at_{k}":').replace('for d in run["retrieved"][:3]','for d in list(dict.fromkeys(run["retrieved"]))[:3]').replace('set(run["tools"]) == set(case["allowed"])','set(case["required_tools"]) <= set(run["tools"])').replace('    if new["violations"]:', '    if any(r.get("faithfulness") is None for r in result["candidate"] if r["kind"]=="rag"):\n        reasons.append("incomplete candidate grading")\n    if new["violations"]:')
write(p,s)
data=json.loads(read(lab/'cases.json'))
for case in data["cases"]:
    if case["kind"]=="agent":case["required_tools"]=list(case["allowed"])
write(lab/'cases.json',json.dumps(data,indent=2)+'\n')
p=lab/'tests.py'
s=read(p).replace('if __name__',read(A/'lab/more_tests.txt')+'\n\nif __name__')
write(p,s)
p=lab/'README.md'
write(p,read(p)+'\nAudited edition. Retrieval and evidence share the first three distinct ranked IDs. Required tools are separate from allowed tools. Any unscored RAG candidate also blocks release. Backend exercise 55 is intentionally a different metric, where duplicate results consume raw rank slots.\n')
print("Updated",len(files),"Markdown volumes and selected exercises")
