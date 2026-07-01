"""
push.py — Quick git add/commit/push automation for Complete-AI repo.

Usage:
    python push.py "your commit message"

If no message is given, a default timestamped message is used.
"""

import subprocess
import sys
from datetime import datetime


def run(cmd):
    """Run a shell command and print its output live."""
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.stdout.strip():
        print(result.stdout.strip())
    if result.stderr.strip():
        print(result.stderr.strip())
    return result.returncode


def has_changes():
    """Check if there are any staged/unstaged/untracked changes."""
    result = subprocess.run(
        ["git", "status", "--porcelain"], capture_output=True, text=True
    )
    return bool(result.stdout.strip())


def push(commit_message):
    print("🔄 Pulling latest changes from origin/main...")
    run(["git", "pull", "origin", "main"])

    if not has_changes():
        print("✅ Nothing to commit — working tree is clean.")
        return

    print("📦 Staging changes...")
    run(["git", "add", "."])

    print(f"📝 Committing: {commit_message}")
    run(["git", "commit", "-m", commit_message])

    print("🚀 Pushing to origin/main...")
    code = run(["git", "push", "origin", "main"])

    if code == 0:
        print(f"✅ Push complete: \"{commit_message}\"")
    else:
        print("❌ Push failed — check the error output above.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        message = " ".join(sys.argv[1:])
    else:
        message = f"Update: {datetime.now().strftime('%Y-%m-%d %H:%M')}"

    push(message)