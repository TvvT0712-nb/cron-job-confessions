import os, subprocess, sys, tempfile, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
LINE = "In my defense, I woke every minute with no memory, assumed a month had passed, and ran it again—1,440 debuts, zero learning."
def test_line_constraints():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip()
    for token in ("minute", "month", "1,440"):
        assert token in LINE
def test_program_writes_exact_line(tmp_path=None):
    with tempfile.TemporaryDirectory() as d:
        env = dict(os.environ, OUTPUT_DIR=d)
        subprocess.run([sys.executable, "-P", "-s", str(ROOT/"main.py")], check=True, env=env, timeout=10)
        data = (pathlib.Path(d)/"entry.txt").read_bytes()
        assert data.decode("utf-8") == LINE + "\n"
        assert len(data.decode("utf-8").rstrip("\n")) <= 140
if __name__ == "__main__":
    test_line_constraints(); test_program_writes_exact_line(); print("tests ok", len(LINE))
