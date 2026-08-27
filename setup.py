#!/usr/bin/env python3

import shutil
import subprocess
import sys
from pathlib import Path


# Project directory = directory where this script exists
PROJECT_DIR = Path(__file__).resolve().parent


def info(message):
    print(f"[INFO] {message}")


def error(message):
    print(f"[ERROR] {message}")
    sys.exit(1)


def run_command(command, description):
    info(description)

    try:
        result = subprocess.run(
            command,
            cwd=PROJECT_DIR,
            check=True
        )
        return result
    except subprocess.CalledProcessError as exc:
        error(f"Command failed with exit code {exc.returncode}: {' '.join(command)}")
    except FileNotFoundError:
        error(f"Required command not found: {command[0]}")


def check_command(command):
    return shutil.which(command) is not None


def main():
    print("=" * 60)
    print("       Twenty CRM - Local Setup Automation")
    print("=" * 60)

    # 1. Verify project directory
    info("Checking project directory...")

    if not (PROJECT_DIR / "package.json").exists():
        error("package.json not found. Script must be inside the project directory.")

    if not (PROJECT_DIR / "yarn.lock").exists():
        error("yarn.lock not found. Incorrect project directory.")

    info(f"Project directory verified: {PROJECT_DIR}")

    # 2. Check required tools
    info("Checking required tools...")

    required_tools = ["node", "yarn", "docker"]

    for tool in required_tools:
        if not check_command(tool):
            error(f"{tool} is not installed or not available in PATH.")

    info("All required tools are installed.")

    # 3. Display versions
    info("Checking dependency versions...")

    run_command(
        ["node", "--version"],
        "Node.js version:"
    )

    run_command(
        ["yarn", "--version"],
        "Yarn version:"
    )

    run_command(
        ["docker", "--version"],
        "Docker version:"
    )

    # 4. Install dependencies
    run_command(
        ["yarn", "install", "--immutable"],
        "Installing project dependencies..."
    )

    # 5. Start local Twenty server
    run_command(
        ["yarn", "twenty", "docker:start"],
        "Starting local Twenty server..."
    )

    # 6. Verify server status
    run_command(
        ["yarn", "twenty", "docker:status"],
        "Checking Twenty server status..."
    )

        # 7. Verify local application
    info("Verifying local Twenty application...")

    try:
        import urllib.request

        with urllib.request.urlopen(
            "http://localhost:2020",
            timeout=10
        ) as response:
            if response.status != 200:
                error(f"Twenty server returned HTTP status {response.status}")

        info("Twenty application is running successfully.")

    except Exception as exc:
        error(f"Could not reach Twenty application: {exc}")

    print()
    print("=" * 60)
    print("          SETUP COMPLETED SUCCESSFULLY")
    print("=" * 60)
    print("Twenty server: http://localhost:2020")
    print("=" * 60)


if __name__ == "__main__":
    main()
