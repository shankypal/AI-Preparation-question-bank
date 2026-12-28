"""Run every exercise offline. An assertion failure is a test failure."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
failures = []
for i in range(1, 31):
    file = root / f"s{i:02}.py"
    try:
        subprocess.run([sys.executable, "-E", "-B", str(file)], timeout=20, check=True)
    except (subprocess.SubprocessError, OSError) as exc:
        print(file.name, exc)
        failures.append(file.name)
print(f"{30-len(failures)}/30 passed")
sys.exit(bool(failures))
