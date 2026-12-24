from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_TOOLS = ROOT / "platform" / "tools" / "repo"
if str(REPO_TOOLS) not in sys.path:
    sys.path.insert(0, str(REPO_TOOLS))

import check_docs_paths  # noqa: E402


def test_active_docs_paths_are_valid() -> None:
    proc = subprocess.run(
        ["python3", "scripts/reportctl.py", "check-docs-paths"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout


def test_generated_dirs_are_allowed_but_lookalikes_are_not(tmp_path: Path) -> None:
    doc = tmp_path / "AGENTS.md"
    doc.write_text(
        "Allowed: `platform/web/node_modules`, `platform/web/node_modules/`,\n"
        "`platform/web/public/artifacts`, `platform/web/public/artifacts/a/b.png`,\n"
        "`platform/web/public/data/v1`, `platform/web/public/data/v1/index.json`.\n"
        "Broken: `platform/web/node_modules_old`, `platform/web/public/artifacts2/a.png`,\n"
        "`platform/web/src/not_there.tsx`.\n",
        encoding="utf-8",
    )
    row = check_docs_paths._scan_file(doc, root=tmp_path)
    assert row["broken_paths"] == [
        "platform/web/node_modules_old",
        "platform/web/public/artifacts2/a.png",
        "platform/web/src/not_there.tsx",
    ]


def test_readme_relative_links_exist() -> None:
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    targets = [t for t in re.findall(r"\]\(([^)\s]+)\)", text) if "://" not in t and t[0] != "#"]
    assert targets
    assert [t for t in targets if not (ROOT / t).exists()] == []
