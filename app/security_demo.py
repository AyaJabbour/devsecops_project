import subprocess

def run_command():
    subprocess.call("echo Hello", check=True)

run_command()
