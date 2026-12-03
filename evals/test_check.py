#!/usr/bin/env python3
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
script = os.path.join(here, "..", "plugins", "japan-market-research", "scripts", "check_report.py")
def run(name):
    r = subprocess.run([sys.executable, script, os.path.join(here, name)], capture_output=True, text=True)
    return r.returncode, r.stdout
good, _ = run("sample-good.md")
bad, out = run("sample-bad.md")
assert good == 0, "sample-good should pass"
assert bad == 1, "sample-bad should fail"
for needle in ["Missing section: ## Not covered", "without a label", "no Japanese quote", "URL must start", "source date", "label must be"]:
    assert needle in out, f"expected problem not reported: {needle}"
print("ok")
