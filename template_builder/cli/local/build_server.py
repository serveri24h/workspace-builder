# Start a bash shell
import subprocess
import os

def build_django_server(project_dir:str, builder_dir:str):
    proc = subprocess.Popen(
        ["bash"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    # Send commands
    if not os.path.exists(f"{project_dir}/server/"):
        proc.stdin.write(f"mkdir {project_dir}/server\n")
        proc.stdin.write(f"bash {builder_dir}/modules/server/django/prepare.sh\n")
        proc.stdin.flush()

    # Read output
    out, err = proc.communicate("exit\n")
    print(err)