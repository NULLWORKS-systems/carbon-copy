"""Build the three canonical static pages and a complete independent-review kit."""
import argparse
import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
PAGES = ["carbon-copy.html", "carbon-copy-advanced.html", "carbon-copy-year.html"]
FILES = PAGES + ["README.md", "EXTRACT.txt", "RESTORE.txt", "SAMPLE.json",
                 "PACKET-SCHEMA.json", "LICENSE-ORIGINAL.txt", "LICENSE-MIT.txt", "RED-TEAM.md",
                 "TEST-STATUS.md", "build_site.py", "tests/test_logic.cjs",
                 "tests/test_home.cjs", "tests/test_regressions.cjs",
                 "tests/test_v191.cjs", "tests/test_browser.py"]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    out = parser.parse_args().output.resolve()
    if out == ROOT or ROOT in out.parents:
        parser.error("Choose output outside the source tree.")
    missing = [f for f in FILES if not (ROOT / f).is_file()]
    if missing:
        parser.error("Missing required files: " + ", ".join(missing))
    out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp)
        for f in PAGES:
            shutil.copyfile(ROOT / f, stage / f)
        name = "NULLWORKS-Carbon-Copy-v1.9.1.zip"
        with ZipFile(stage / name, "w", ZIP_DEFLATED) as z:
            for f in FILES:
                z.write(ROOT / f, f)
        out.mkdir(parents=True, exist_ok=True)
        for f in PAGES + [name]:
            os.replace(stage / f, out / f)
    print(out)

if __name__ == "__main__":
    main()
