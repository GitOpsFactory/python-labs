import subprocess

def run_cmd(cmd):
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout

print(run_cmd(["wsl", "kubectl", "get", "pods"]))
print(run_cmd(["wsl", "kubectl", "get", "nodes"]))