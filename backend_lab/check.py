"""Run each numbered solution in a clean process and check its printed result."""
import sys, subprocess, json, os
from pathlib import Path

root = Path(__file__).resolve().parent
expected = json.loads((root/"expected.json").read_text(encoding="utf8"))
failures = []
if unknown := set(sys.argv[1:]) - expected.keys():
    sys.exit(f"Unknown scripts {sorted(unknown)}")
for file,want in expected.items():
    if len(sys.argv)>1 and file not in sys.argv[1:]:
        continue
    try:
        cmd = [sys.executable, file]
        if file in {"p47.py", "p48.py"} and os.getenv("MCP_SITE"):
            cmd = [sys.executable, "-c", "import site,os,sys,runpy;site.addsitedir(os.environ['MCP_SITE']);runpy.run_path(sys.argv[1],run_name='__main__')", file]
        result = subprocess.run(cmd, cwd=root, timeout=90,
            env={**os.environ,"PYTHONUTF8":"1","PYTHONDONTWRITEBYTECODE":"1"},
            encoding="utf8",errors="replace",capture_output=True)
        if result.returncode or result.stdout.strip() != want:
            failures.append(file)
            print(file,"expected",repr(want),"got",repr(result.stdout[-200:]),result.stderr[-600:])
    except subprocess.TimeoutExpired:
        failures.append(file)
        print(file,"timeout")
print("Failures:", failures)
sys.exit(bool(failures))
