import sys
import os
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add the script's directory to sys.path
sys.path.insert(0, str(Path('bio-research/skills/nextflow-development/scripts').absolute()))

import check_environment

def test_check_docker_timeout():
    print("Testing check_docker with timeout:")
    with patch('subprocess.run') as mock_run:
        import subprocess
        mock_run.side_effect = subprocess.TimeoutExpired(cmd=['docker', 'info'], timeout=15)

        result = check_environment.check_docker()
        print(f"Result: {result.name}, Passed: {result.passed}, Message: {result.message}")
        if not result.passed and "timed out" in result.message:
            print("SUCCESS: Timeout handled correctly.")
        else:
            print("FAILURE: Timeout not handled as expected.")

def test_check_nextflow_malformed_version():
    print("\nTesting check_nextflow with malformed version:")
    with patch('subprocess.run') as mock_run:
        mock_result = MagicMock()
        mock_result.stdout = "nextflow version NOT_A_VERSION"
        mock_result.stderr = ""
        mock_result.returncode = 0
        mock_run.return_value = mock_result

        result = check_environment.check_nextflow()
        print(f"Result: {result.name}, Passed: {result.passed}, Message: {result.message}")
        # Current implementation returns Passed: True, Message: Nextflow installed (version unknown)
        # We might want to harden this to require a version if possible, but let's see current behavior.

if __name__ == "__main__":
    test_check_docker_timeout()
    test_check_nextflow_malformed_version()
