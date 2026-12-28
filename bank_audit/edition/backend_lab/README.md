# Python and AI backend lab

Use Python 3.14 in an isolated environment. Run these commands from the extracted backend_lab folder. Activate the environment before installing dependencies.

```sh
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# On macOS or Linux use source .venv/bin/activate instead
python -m pip install -r requirements.txt
python p01.py
python check.py p01.py p02.py
python check.py
```

Each file contains its own sample input. Edit the fixture or add an assertion to try an edge case. The runner launches a fresh process per file and compares standard output with expected.json. A successful run ends with `Failures: []`. Installation requires package access. No API keys, Redis server or model downloads are needed for the exercises. The package list pins direct dependencies only.

The examples use local data, small numeric vectors, scripted decisions, in-process MCP and FastAPI tests, local Chroma, mock HTTP and simulated Redis responses. These checks cover sample behavior. A deployment also needs live integration, load, disconnect, recovery and permission tests.
