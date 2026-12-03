"""p8_03 ODIN on the saved the earlier study models (plan v6 section 6). Thin wrapper: runs p8_02 with --arms odin, so the
windows are built with exactly the same code. Reference only (no hypothesis).

  python scripts\\p8_03_odin.py --model trace_moe --attack TCP_IP-DoS-UDP --seed 42 --tag full --execute
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
args = sys.argv[1:]
if "--arms" in args:
    raise SystemExit("p8_03 always runs the odin arm; do not pass --arms")
sys.exit(subprocess.call([sys.executable, "-I", str(HERE / "p8_02_finetune.py"), "--arms", "odin", *args]))
