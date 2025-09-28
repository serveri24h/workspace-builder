# Start a bash shell
import subprocess

def build_docker_file(builder_dir:str):
    proc = subprocess.Popen(
        ["bash"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    # Send commands
    proc.stdin.write(f"cd {builder_dir}/cli/local/sh && bash compile.sh\n")
    proc.stdin.flush()

    # Read output
    out, err = proc.communicate("exit\n")
    print(err)
