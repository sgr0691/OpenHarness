#!/usr/bin/env python3
"""
Final verification script for OpenHarness MVP
Demonstrates that all core components work together
"""

import os
import sys
import json
import subprocess


def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        import openharness
        from openharness.core.harness import SimpleHarness, Observation
        from openharness.tools.tool import Tool
        from openharness.tools.read_file import ReadFileTool
        from openharness.tools.write_file import WriteFileTool
        from openharness.tools.search import SearchTool
        from openharness.tools.run_tests import RunTestsTool
        from openharness.harnesses.bugfix.harness import BugFixHarness
        from openharness.trajectory.store import TrajectoryStore

        print("✓ All imports successful")
        return True
    except Exception as e:
        print(f"✗ Import failed: {e}")
        return False


def test_harness_creation():
    """Test that we can create a harness"""
    print("\nTesting harness creation...")
    try:
        from openharness.harnesses.bugfix.harness import BugFixHarness

        harness = BugFixHarness()
        print("✓ Harness created successfully")
        return True
    except Exception as e:
        print(f"✗ Harness creation failed: {e}")
        return False


def test_tools():
    """Test that tools work correctly"""
    print("\nTesting tools...")
    try:
        from openharness.tools.read_file import ReadFileTool
        from openharness.tools.write_file import WriteFileTool
        from openharness.tools.search import SearchTool

        # Test write file
        write_tool = WriteFileTool()
        result = write_tool.run(path="test_file.txt", content="Hello World")
        assert "Successfully wrote" in result

        # Test read file
        read_tool = ReadFileTool()
        result = read_tool.run(path="test_file.txt")
        assert result == "Hello World"

        # Test search
        search_tool = SearchTool()
        result = search_tool.run(pattern="Hello", path=".")
        assert "test_file.txt" in result

        # Cleanup
        os.remove("test_file.txt")

        print("✓ All tools working correctly")
        return True
    except Exception as e:
        print(f"✗ Tools test failed: {e}")
        return False


def test_trajectory_storage():
    """Test that trajectory storage works"""
    print("\nTesting trajectory storage...")
    try:
        from openharness.trajectory.store import TrajectoryStore
        import tempfile
        import shutil

        # Create temp directory
        temp_dir = tempfile.mkdtemp()
        try:
            store = TrajectoryStore(storage_dir=temp_dir)

            # Save a trajectory
            episode_data = {
                "task": {"description": "test task"},
                "actions": [{"tool": "test", "input": {}, "output": "test"}],
                "reward": 1.0,
            }

            traj_id = store.save_trajectory(episode_data)
            assert traj_id is not None

            # Load trajectory
            loaded = store.load_trajectory(traj_id)
            assert loaded is not None
            assert loaded["task"]["description"] == "test task"

            # List trajectories
            trajectories = store.list_trajectories()
            assert len(trajectories) == 1

            print("✓ Trajectory storage working correctly")
            return True
        finally:
            shutil.rmtree(temp_dir)
    except Exception as e:
        print(f"✗ Trajectory storage test failed: {e}")
        return False


def test_cli_basic():
    """Test that CLI works at a basic level"""
    print("\nTesting CLI...")
    try:
        result = subprocess.run(
            [sys.executable, "-m", "openharness.cli.run", "--help"],
            capture_output=True,
            text=True,
            cwd="/Users/sergio/Developer/Side-Projects/OpenHarness",
        )

        assert result.returncode == 0
        assert "OpenHarness" in result.stdout
        assert "play" in result.stdout
        assert "train" in result.stdout

        print("✓ CLI working correctly")
        return True
    except Exception as e:
        print(f"✗ CLI test failed: {e}")
        return False


def main():
    """Run all verification tests"""
    print("OpenHarness MVP Final Verification")
    print("=" * 40)

    tests = [
        test_imports,
        test_harness_creation,
        test_tools,
        test_trajectory_storage,
        test_cli_basic,
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1

    print(f"\nResults: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed! OpenHarness MVP is working correctly.")
        return 0
    else:
        print("❌ Some tests failed. Please check the output above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
