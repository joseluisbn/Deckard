import subprocess
from typing import List, Tuple
from src.deckard.core.osdetect import is_windows

def run_command(cmd: List[str]) -> Tuple[int, str, str]:
    """
    Run a command either natively (Linux) or through WSL (Windows).
    Returns (returncode, stdout, stderr).
    """
    if is_windows():
        full_cmd = ["wsl"] + cmd
    else:
        full_cmd = cmd

    result = subprocess.run(full_cmd, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr
