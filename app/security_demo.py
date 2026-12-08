import subprocess

def run_command():
    subprocess.call("echo Hello", shell=True)

run_command()