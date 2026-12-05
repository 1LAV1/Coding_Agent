import subprocess
from pathlib import Path

WORKSPACE = Path.cwd().resolve()



def get_changed_files():
    result = subprocess.run(
        ["git", "status", "--short"],
        cwd=WORKSPACE,
        capture_output=True,
        text=True,
        timeout=10
    )

    if result.returncode != 0:
        raise RuntimeError(f"Git error: {result.stderr.strip()}")

    return result.stdout.strip() or "No changed files found."


