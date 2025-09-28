# Start a bash shell
import subprocess
import os

def build_directory(project_dir:str, builder_dir:str):
    proc = subprocess.Popen(
        ["bash"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    # Send commands
    proc.stdin.write(f"mkdir {project_dir}/local\n")
    proc.stdin.write(f"bash {builder_dir}/modules/ingress/prepare.sh\n")
    proc.stdin.write(f"bash {builder_dir}/modules/database/prepare.sh\n")
    proc.stdin.flush()

    # Read output
    out, err = proc.communicate("exit\n")
    print(err)