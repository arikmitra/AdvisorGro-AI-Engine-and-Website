import os
import pathlib
import subprocess
import sys

# Windows needs SYSTEMROOT etc. to start Python, and APPDATA/USERPROFILE/LOCALAPPDATA so it can
# find user-site packages (pip install --user puts httpx under %APPDATA%\\Python\\...).
# Everything else stays stripped.
_KEEP = ("SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "TEMP", "TMP",
         "APPDATA", "LOCALAPPDATA", "USERPROFILE", "HOME")


def test_golden_evals_pass():
    root = pathlib.Path(__file__).resolve().parents[2]
    env = {k: os.environ[k] for k in _KEEP if k in os.environ}
    env.update({"PYTHONPATH": str(root / "backend" / "src"), "PATH": ""})
    r = subprocess.run([sys.executable, str(root / "evals" / "run_golden.py")], capture_output=True, text=True,
                       env=env, check=False)
    assert r.returncode == 0, r.stdout + r.stderr
