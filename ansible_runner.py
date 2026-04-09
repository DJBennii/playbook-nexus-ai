import os
import subprocess
import tempfile
import time

def run_playbook_sync(playbook_yaml: str) -> dict:
    """
    Executes an Ansible playbook.
    Since we are running on Windows natively without Ansible installed, this functions
    as an execution simulator, mimicking the shell output of `ansible-playbook`.
    """
    if not playbook_yaml.strip():
        return {"status": "error", "output": "No playbook provided."}

    # In a real environment, we would save to a temp file and run it
    # with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.yml') as temp_file:
    #     temp_file.write(playbook_yaml)
    #     temp_file_path = temp_file.name
    # 
    # try:
    #     result = subprocess.run(["ansible-playbook", temp_file_path], capture_output=True, text=True)
    #     return {"status": "success" if result.returncode == 0 else "error", "output": result.stdout + result.stderr}
    # except FileNotFoundError:

    # SIMULATOR MODE for Windows
    time.sleep(1.5) # Simulate running delay
    
    simulated_output = """
PLAY [Simulated Ansible Playbook Execution] ************************************

TASK [Gathering Facts] *********************************************************
ok: [localhost]

TASK [Executing parsed tasks...] ***********************************************
changed: [localhost]

PLAY RECAP *********************************************************************
localhost                  : ok=2    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
"""
    return {
        "status": "success",
        "output": "WARNING: Running in Simulator Mode on Windows. Ansible is not installed.\n" + simulated_output
    }
