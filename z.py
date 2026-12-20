#!/usr/bin/env python3
"""Build the example with the pinned Pain checkout as the Bazel root."""

import argparse
import json
import os
from pathlib import Path
import signal
import subprocess
import tempfile

root = Path(__file__).resolve().parent
pain = root / "pain"
cache = os.environ.get("PAIN_BAZEL_CACHE_DIR", Path.home() / ".cache/pain")
cache = str(Path(cache).resolve()) if cache else ""


def bazel(action, *args):
    command = [
        "bazel", action, "-c", "opt", f"--disk_cache={cache}",
        f"--inject_repository=pain_examples={root / 'cpp'}", "@pain_examples//:open_stream",
    ]
    if action == "run":
        command.extend(["--", *args])
    result = subprocess.run(command, cwd=pain)
    if result.returncode:
        raise SystemExit(result.returncode)


def smoke_test(home):
    """Use only the binaries and cluster state inside the temporary directory."""
    env = dict(os.environ, DESTDIR=str(home / "install"), PAIN_BAZEL_CACHE_DIR=cache)
    subprocess.run(["./z.py", "install"], cwd=pain, env=env, check=True)
    binaries = home / "install/bin"

    def pctl(*args):
        cmd = [binaries / "pctl", "--home", home / "state", "--core-dir", binaries, "--json", *args]
        result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, timeout=180)
        if result.returncode:
            raise SystemExit(result.stdout)
        return json.loads(result.stdout)["data"]

    def terminate(signum, frame):
        raise SystemExit(128 + signum)

    signal.signal(signal.SIGTERM, terminate)
    pctl("cluster", "create", "demo", "--machine", "127.0.0.1")
    try:
        cluster = pctl("cluster", "deploy", "demo")
        pctl("pool", "create", "streams", "--cluster", "demo")
        for action in ("create", "open"):
            bazel("run", action, cluster["endpoint"], "streams", "/hello")
    finally:
        pctl("cluster", "stop", "demo", "--confirm", "demo")


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("action", choices=("build", "run", "test"))
parser.add_argument("args", nargs=argparse.REMAINDER, help="create|open ENDPOINT POOL PATH")
options = parser.parse_args()
if options.action != "run" and options.args:
    parser.error(f"{options.action} takes no arguments")
if not (pain / "MODULE.bazel").is_file():
    parser.error("run git submodule update --init pain first")

if options.action == "test":
    with tempfile.TemporaryDirectory(prefix="pain-example-") as directory:
        smoke_test(Path(directory))
else:
    bazel(options.action, *options.args)
