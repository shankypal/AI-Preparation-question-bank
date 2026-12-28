from pathlib import Path
from contextlib import contextmanager
from tempfile import TemporaryDirectory, NamedTemporaryFile

@contextmanager
def publish(path: Path):
    f = NamedTemporaryFile(mode="w", encoding="utf8", dir=path.parent, delete=False)
    tmp = Path(f.name)
    try:
        with f:
            yield f
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)

with TemporaryDirectory() as folder:
    p = Path(folder)/"release.txt"
    p.write_text("v1", encoding="utf8")
    try:
        with publish(p) as out:
            out.write("broken")
            raise ValueError
    except ValueError:
        assert p.read_text(encoding="utf8") == "v1"
    with publish(p) as out:
        out.write("v2")
    print(p.read_text(encoding="utf8"))
