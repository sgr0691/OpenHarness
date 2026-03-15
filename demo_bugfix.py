#!/usr/bin/env python3
"""
Demo script showing how an AI agent would use OpenHarness to fix bugs
"""

import json
import subprocess
import sys


def run_harness_action(action):
    """Run a single action through the harness and return the result"""
    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "openharness.cli.run",
            "play",
            "bugfix",
            "--max-steps",
            "1",
        ],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd="/Users/sergio/Developer/Side-Projects/OpenHarness/sample_project",
    )

    stdout, stderr = proc.communicate(input=json.dumps(action))
    return stdout, stderr, proc.returncode


def main():
    print("OpenHarness BugFix Demo")
    print("=" * 30)
    print("Task: Fix failing test in calculator.py")
    print()

    # Step 1: Read the test to understand what's failing
    print("Step 1: Reading failing test...")
    action1 = {"tool": "read_file", "input": {"path": "test_calculator.py"}}
    stdout1, stderr1, rc1 = run_harness_action(action1)
    print("Output:")
    print(stdout1[-500:] if len(stdout1) > 500 else stdout1)  # Last 500 chars
    print()

    # Step 2: Read the faulty implementation
    print("Step 2: Reading faulty implementation...")
    action2 = {"tool": "read_file", "input": {"path": "calculator.py"}}
    stdout2, stderr2, rc2 = run_harness_action(action2)
    print("Output:")
    print(stdout2[-500:] if len(stdout2) > 500 else stdout2)
    print()

    # Step 3: Run tests to see current state
    print("Step 3: Running tests to confirm failures...")
    action3 = {
        "tool": "run_tests",
        "input": {"test_command": "python3 -m pytest test_calculator.py -v"},
    }
    stdout3, stderr3, rc3 = run_harness_action(action3)
    print("Output:")
    print(stdout3[-500:] if len(stdout3) > 500 else stdout3)
    print()

    # Step 4: Fix the multiply function
    print("Step 4: Fixing the multiply function...")
    fixed_calculator = '''def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    # Fixed: correct multiplication
    return a * b

def divide(a, b):
    """Divide a by b"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b'''

    action4 = {
        "tool": "write_file",
        "input": {"path": "calculator.py", "content": fixed_calculator},
    }
    stdout4, stderr4, rc4 = run_harness_action(action4)
    print("Output:")
    print(stdout4[-500:] if len(stdout4) > 500 else stdout4)
    print()

    # Step 5: Run tests again to verify fix
    print("Step 5: Running tests to verify fix...")
    action5 = {
        "tool": "run_tests",
        "input": {"test_command": "python3 -m pytest test_calculator.py -v"},
    }
    stdout5, stderr5, rc5 = run_harness_action(action5)
    print("Output:")
    print(stdout5[-500:] if len(stdout5) > 500 else stdout5)
    print()

    print("Demo complete!")


if __name__ == "__main__":
    main()
