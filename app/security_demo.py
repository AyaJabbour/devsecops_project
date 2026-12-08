import subprocess

def run_command():
    subprocess.run(["echo", "Hello"], check=True)

run_command()