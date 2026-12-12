"""Hồi quy cho lỗi CLI học viên có thể gặp khi chạy trên Windows hoặc điền tài liệu."""

from __future__ import annotations

import os
import subprocess
import sys

from voice_agent.cli import count_todos, main
from voice_agent.transcript import TranscriptLogger

from .conftest import ROOT


def test_count_todos_counts_unfilled_cells_only():
    text = "Fail nếu còn chữ `TODO`.\n| STT | TODO | TODO |\nTODO: viết phần này"
    assert count_todos(text) == 3


def test_count_todos_ignores_explanation_in_backticks():
    assert count_todos("`voice-agent submission-check` fail nếu còn chữ `TODO`.") == 0


def test_templates_only_have_unfilled_cells_not_instruction_todo():
    """Sau khi điền hết ô bảng, câu hướng dẫn không được làm submission-check fail."""
    for rel in ("ARCHITECTURE.md", "docs/EVALUATION.md"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        head = text.split("\n## ", 1)[0]
        assert count_todos(head) == 0, rel


def test_cli_output_survives_non_utf8_console(tmp_path):
    """Redirect/pipe trên Windows (cp1252) không được làm CLI crash vì ký tự ✓ ✗."""
    env = {**os.environ, "PYTHONIOENCODING": "cp1252", "OPENAI_API_KEY": "sk-test-not-a-real-key"}
    env.pop("PYTHONUTF8", None)
    proc = subprocess.run(
        [sys.executable, "-m", "voice_agent.cli", "eval"],
        cwd=ROOT,
        env=env,
        capture_output=True,
    )
    assert b"UnicodeEncodeError" not in proc.stderr, proc.stderr.decode("utf-8", "replace")
    assert proc.returncode == 0


def test_latency_uses_measured_events_and_expands_glob(tmp_path, capsys):
    transcript = TranscriptLogger("first", log_dir=tmp_path)
    transcript.write("assistant", "Chào bạn", greeting=True)
    for seconds in range(1, 11):
        transcript.write_latency(seconds)
    old = TranscriptLogger("old", log_dir=tmp_path)
    old.write("user", "Có câu hỏi")

    assert main(["latency", str(tmp_path / "transcript-*.jsonl"), str(transcript.path)]) == 0
    assert "10 lượt | TB 5.500 s | p90 9.000 s" in capsys.readouterr().out


def test_latency_reports_legacy_transcript_without_measurements(tmp_path, capsys):
    transcript = TranscriptLogger("old", log_dir=tmp_path)
    transcript.write("user", "Có câu hỏi")
    assert main(["latency", str(transcript.path)]) == 1
    assert "chưa có số đo" in capsys.readouterr().out
