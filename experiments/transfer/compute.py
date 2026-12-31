"""Private child of the registered entry point, in the same process group."""
import os
from pathlib import Path
import runpy
import sys
import contextlib

if __name__ == "__main__":
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    if len(sys.argv) != 3 or sys.argv[1] != "--output":
        raise SystemExit("Use the registered entry point.")
    dest = Path(sys.argv[2])
    if dest.name not in ("reproduce.json", "thick.json") or dest.parent.parent != Path("run-output"):
        raise SystemExit("Invalid stage output.")
    stage = dest.stem
    script = Path(__file__).with_name("wall_check.py")
    sys.argv = [str(script), stage]
    if stage == "thick":
        sys.argv.extend(["--baseline", "results/transfer-20261231/reproduce.json"])
    with dest.open("x", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
        runpy.run_path(str(script), run_name="__main__")
