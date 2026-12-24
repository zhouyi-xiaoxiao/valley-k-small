from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_run_lets_report_scripts_import_vkcore(tmp_path: Path) -> None:
    (tmp_path / "caller_module.py").write_text("NAME = 'kept'\n", encoding="utf-8")
    code = (
        "import caller_module, vkcore, pathlib; "
        "print(pathlib.Path.cwd().name, caller_module.NAME, vkcore.__file__)"
    )
    proc = subprocess.run(
        [
            sys.executable,
            "scripts/reportctl.py",
            "run",
            "--report",
            "ring_valley_dst",
            "--",
            sys.executable,
            "-c",
            code,
        ],
        cwd=ROOT,
        env={**os.environ, "PYTHONPATH": str(tmp_path)},
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout
    report_dir, kept, vkcore_file = proc.stdout.split(maxsplit=2)
    assert report_dir == "ring_valley_dst"
    assert kept == "kept"
    assert Path(vkcore_file.strip()).is_relative_to(ROOT / "packages" / "vkcore" / "src")
