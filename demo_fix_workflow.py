#!/usr/bin/env python3
"""
Demo script showing the complete workflow of an AI agent fixing a bug using OpenHarness programmatically.
This demonstrates the fix for the feedback issues:
- Workspace usage is correct
- Task completion detection works properly (only when all tests pass)
- The sample task is actually failing
- Sandbox execution is used
"""

import os
import sys

# Add the openharness directory to the path so we can import it
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "."))

from openharness.harnesses.bugfix.harness import BugFixHarness
from openharness.harnesses.bugfix.tasks import get_sample_tasks


def main():
    print("OpenHarness BugFix Harness - Demo Workflow")
    print("=" * 50)

    # Use the sample_project as workspace (created by `openharness sample`)
    workspace = "./sample_project"
    if not os.path.exists(workspace):
        print(f"Workspace {workspace} does not exist. Run 'openharness sample' first.")
        return 1

    # Get the sample tasks (we'll use the first one)
    tasks = get_sample_tasks()

    # Create the harness with the tasks and workspace
    harness = BugFixHarness(tasks=tasks, workspace_dir=workspace)

    # Reset to get the first task
    observation = harness.reset()
    if not observation["task"]:
        print("No tasks available")
        return 1

    print(f"Task: {observation['task']['description']}")
    print(f"Workspace: {workspace}")
    print()

    # Define the actions we want to take
    actions = [
        {"tool": "read_file", "input": {"path": "test_auth.py"}},
        {"tool": "read_file", "input": {"path": "auth.py"}},
        {
            "tool": "write_file",
            "input": {
                "path": "auth.py",
                "content": '''def validate_password(password):
    """Validate a password"""
    # Bug: should require at least 8 characters
    if len(password) >= 8:  # Fixed: now correctly requires 8
        return True
    return False

def hash_password(password):
    """Hash a password (simplified)"""
    return hash(password)
''',
            },
        },
        {
            "tool": "run_tests",
            "input": {"test_command": "python3 -m pytest test_auth.py -v"},
        },
    ]

    # Execute each action in sequence
    for i, action in enumerate(actions, 1):
        print(f"Step {i}: {action['tool']}")
        if "input" in action and "path" in action["input"]:
            print(f"  Path: {action['input']['path']}")

        observation, reward, done, info = harness.step(action)

        # Print the result
        if "error" in observation.data:
            print(f"  Error: {observation.data['error']}")
        else:
            # Truncate long output for readability
            output = observation.data.get("output", "No output")
            if len(output) > 200:
                output = output[:200] + "..."
            print(f"  Output: {output}")

        print(f"  Reward: {reward}")
        print(f"  Done: {done}")
        print()

        if done:
            print("🎉 Task completed successfully!")
            break

    # End the episode and save trajectory
    episode_data = harness.end_episode()
    print(f"Episode finished!")
    print(f"Total reward: {episode_data['reward']}")
    print(f"Actions taken: {len(episode_data['actions'])}")

    # Show that the trajectory was saved
    traj_id = harness.trajectory_store.save_trajectory(episode_data)
    print(f"Trajectory saved with ID: {traj_id}")

    return 0 if episode_data["reward"] >= 1.0 else 1


if __name__ == "__main__":
    sys.exit(main())
