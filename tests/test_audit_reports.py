from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
REPO_TOOLS = ROOT / "platform" / "tools" / "repo"
if str(REPO_TOOLS) not in sys.path:
    sys.path.insert(0, str(REPO_TOOLS))

import audit_reports  # noqa: E402


def test_skipped_tex_audit_keeps_the_last_results(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record = tmp_path / "tex_results.json"
    record.write_text('[{"tex": "a.tex", "rc": 0}]\n', encoding="utf-8")
    monkeypatch.setattr(audit_reports, "TEX_JSON", record)
    monkeypatch.setattr(audit_reports.shutil, "which", lambda name: None)

    rows, warnings = audit_reports.run_tex_audit(mode="fast")

    assert rows == []
    assert set(warnings.values()) == {0}
    assert record.read_text(encoding="utf-8") == '[{"tex": "a.tex", "rc": 0}]\n'
