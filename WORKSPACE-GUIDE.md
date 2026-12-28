# Guide to the AI interview workspace

## What to open

|Goal|Start here|Why|
|---|---|---|
|Study, bookmark, revise or take a mock interview|[AI-Interview-Bank.html](AI-Interview-Bank.html)|The complete offline app. Open it in a browser. It contains the questions, answers, styling and interactive code.|
|Plan a study schedule|[AI-Master-Syllabus.html](AI-Master-Syllabus.html)|The 17 domains and 85 lessons organize the material differently from the 14 original volumes. AI-Master-Syllabus.md is its readable source.|
|Find an original troubleshooting case|[AI-Scenario-Index.csv](AI-Scenario-Index.csv)|Spreadsheet of project problems, causes, fixes, trade-offs and spoken answers.|
|Check a correction or run a lab|[Audited edition](bank_audit/edition/)|Prefer these copies over the original subject files and labs in the top folder.|
|Understand the audit|[REPORT.md](bank_audit/REPORT.md)|Explains coverage decisions, known limits and verification.|
|Share the interactive app|Copy AI-Interview-Bank.html|The app works independently. The earlier AI-Audit-Kit.zip contains the audit materials, not this later study app.|

## Where your progress lives

The browser stores bookmarks, completion flags, revision flags, the active mock and mock scores in localStorage under **ai-interview-study-v1**. It does not edit this folder or the HTML file. Search text, filters and expanded answers are temporary. Use **Export progress** at the bottom of the app to download **AI-study-progress.json**. Keep that file somewhere safe. **Restore backup** replaces existing progress after confirmation. It does not merge two histories.

Use the same browser profile and file path. Local file storage varies by browser. If a browser blocks storage, the app warns you that changes are temporary. Export before moving or renaming the file, changing browser profiles, clearing browser data or closing a private session. Opening the HTML alone on a new device does not transfer progress.

## Original subject files

Each name below has a **.html** browser edition and a **.md** Markdown text edition. These are earlier, separate volumes. The similarly named **.zip** files bundle subject materials for transfer. Some subjects have no separate ZIP. There is no need to extract archives to use the app. The folder names below also identify corresponding copies inside bank_audit/edition.

|Subject filename without extension|What it covers|Related practice files and their purpose|
|---|---|---|
|LLM-Interview-Bank|Models, transformers and inference|LLM-exercises.py contains standalone exercises.|
|Prompt-Context-Bank|Instructions, prompts and context|Prompt-Labs.py contains prompt experiments.|
|RAG-Interview-Bank|Retrieval and vector search|rag_lab/engine.py implements retrieval, algorithms.py isolates techniques, demo.py runs examples and test_lab.py checks behavior.|
|Agentic-AI-Bank|Agents and orchestration|agent_lab/workflow.py, tool_agent.py and team.py illustrate different execution patterns. test_cases.py checks them.|
|MCP-A2A-Bank|Integration protocols|protocol_lab/server.py, delegate.py and check.py cover the server, delegation and verification. node/ contains stock.ts and stock.js, fixture.mjs and check.mjs for JavaScript and TypeScript practice.|
|Fine-Tuning-Bank|Training and adaptation|tuning_lab/numerics.py covers the math. train.py and transformers_lab.py cover training examples. gpu_recipe.py is for accelerator practice.|
|LLMOps-MLOps-Bank|Deployment and release controls|ops_lab/release.py, controls.py and test_ops.py demonstrate release decisions and tests. sample/ holds example metrics and reports. ci.yml, alerts.yml, job.yaml and Dockerfile illustrate automation.|
|Python-Backend-Bank|Backend coding|backend_lab/p01.py through p64.py are numbered solutions. check.py checks exercises using expected.json.|
|AI-Frameworks-Bank|Framework selection and use|framework_lab/f01.py through f41.py match framework chapters. promptfooconfig.yaml is a prompt evaluation configuration. Check each exercise's dependencies separately.|
|AI-Security-Bank|Defensive controls and governance|security_lab/s01.py through s30.py are numbered examples. check.py verifies the exercises.|
|AI-System-Design-Bank|14 architecture interviews|design_lab/case-01.mmd through case-14.mmd are Mermaid diagram sources. size.py uses workloads.json for capacity calculations.|
|AI-Cloud-Infrastructure-Bank|Hosting and scaling|cloud_lab/api.py, model.py, mcp_service.py and worker.py represent services. smoke.py checks the setup. Dockerfiles and compose.yaml describe containers. ci/verify.yml, diagrams/, k8s/ and terraform/main.tf cover verification, architecture, deployment and infrastructure.|
|AI-Evaluation-Monitoring-Bank|Evaluation and monitoring|evaluation_lab/evaluate.py scores cases.json. tests.py checks behavior. monitor.py and check_stack.py support monitoring. report.json is sample output. dashboard.json, alerts.yml, datasource.yml, panels.yml and prometheus.yml configure the monitoring stack.|
|AI-Real-World-Projects|12 enterprise projects|project_diagrams/project-01.mmd through project-12.mmd are editable architecture diagrams. AI-Scenario-Index.csv supports filtering cases in a spreadsheet.|

For example, to practice backend question B32, search for B32 in the app, read [the audited lab instructions](bank_audit/edition/backend_lab/README.md), then inspect [p32.py](bank_audit/edition/backend_lab/p32.py). The HTML is for studying code. It does not execute Python.

## Inside bank_audit

|Files or folders|Why they exist|
|---|---|
|edition/|Corrected Markdown volumes, syllabus and supporting labs. It preserves the originals outside the folder.|
|REPORT.md, intro.md, findings.md|The assembled audit and the two text sections used to build it.|
|gap_analysis.csv|One row per syllabus objective. Ratings describe the original evidence before additions.|
|sources.csv, question_index.csv|Original volume counts and hashes, plus original question IDs, files and line numbers.|
|overlap_candidates.csv, tool_inventory.csv|Possible duplicates and literal technology matches. These are review aids, not verdicts.|
|review_data.json|Machine-readable original inventory and syllabus metadata. The app builder uses the syllabus records.|
|cards.json, tool_cards.json|85 lesson questions and 26 tool questions added by the audit.|
|Supplement.md, Review.html|Text and interactive versions of those 111 additions only. They are already included in the main app.|
|worked.md|Five deeper worked cases accompanying the supplement.|
|references.json|Documentation links used in the audit report.|
|lab/README.md|Setup for the additional audit exercises.|
|lab/operations.py, quantitative.py, decisions.py|Practical data and SQL checks, model and metric experiments, and decision and capacity calculations. Corresponding -run.txt files record example output.|
|lab/slow_client.py, lab/more_tests.txt|Slow-client example and extra test source used in preparing the audited edition.|
|inventory.py|Reads the original question banks and builds the inventory and overlap lists.|
|revise.py|Creates corrected copies from the original files. Rerunning it can overwrite edits in edition/.|
|build.py, layout.txt|Build the audit report, CSVs, supplement, smaller Review.html and audit ZIP. layout.txt is the smaller review page template.|
|combine.py, shell.txt|Build the complete AI-Interview-Bank.html. combine.py extracts corrected content using parsing logic from inventory.py, attaches syllabus metadata and adds the supplemental cards. shell.txt contains the study interface, styling and browser logic.|
|study-test.cjs|Node.js smoke test for progress controls, mock sessions, reloads, dashboard and unavailable storage.|

## Dependencies and hidden folders

- **.git/** stores repository metadata and version history. Leave it in place.
- **.design-check/** contains Node.js dependencies including jsdom for interface tests.
- **.infra-check/** contains Python libraries for infrastructure validation, including YAML, Terraform and Kubernetes tooling.
- **.mcp-deps/** contains local Python dependencies used by protocol and related lab checks.
- **node_modules/** contains installed JavaScript packages. package.json lists dependencies and package-lock.json records the resolved versions.
- **__pycache__/** contains Python's generated bytecode cache.
- **README.md** gives local instructions. **requirements.txt** lists Python packages. **.dockerignore** excludes files from container builds. **.yaml** and **.yml** are configuration files. **.mmd** files are diagram text for a Mermaid viewer.

These development folders are unnecessary for opening the complete HTML. Keep them if you plan to run the existing checks. Read the relevant lab README before running examples. Some need additional packages, credentials, hardware or paid external services.

## If you maintain the app

For the teaching edition, teach.py uses the original parser in combine.py together with foundations.txt, decoder.txt, terms.txt and teaching-cases.txt. Running combine.py alone will restore the short-answer format. The original 2,183 entries plus 111 additions produce 2,294 entries. The audit ZIP and the main HTML are separate build outputs. For interface changes edit bank_audit/shell.txt, then run **python bank_audit/teach.py** from the workspace root with Mistune installed. This overwrites AI-Interview-Bank.html. Run **node bank_audit/study-test.cjs** to check the interface. Back up your edits and progress first. Keep question IDs stable because the app uses them to associate progress with questions. If adding questions, also update fixed totals in the template, builder assertions and tests.

