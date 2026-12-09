"""The card backup: exact copy, checksum, and nothing written to the source."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from trioplus.cli import main  # noqa: E402


def test_backup_copies_byte_for_byte(tmp_path):
    src = tmp_path / "TRIOPLUS.DAT"
    src.write_bytes(b"TLFA" + bytes(range(256)) * 40)
    out = tmp_path / "copies"

    assert main(["backup", str(src), "-o", str(out)]) == 0

    copies = list(out.iterdir())
    assert len(copies) == 1
    assert copies[0].read_bytes() == src.read_bytes()
    # the source must be untouched
    assert src.read_bytes() == b"TLFA" + bytes(range(256)) * 40


def test_backup_reports_a_missing_file(tmp_path):
    assert main(["backup", str(tmp_path / "nichts.dat"), "-o", str(tmp_path)]) == 2
