import sys
import os
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add the script's directory to sys.path
sys.path.insert(0, str(Path('bio-research/skills/nextflow-development/scripts').absolute()))

import check_environment

def test_check_nextflow_malformed_version():
    print("\nTesting check_nextflow with malformed version:")
    with patch('shutil.which') as mock_which, patch('subprocess.run') as mock_run:
        mock_which.return_value = "/usr/local/bin/nextflow"
        mock_result = MagicMock()
        mock_result.stdout = "nextflow version NOT_A_VERSION"
        mock_result.stderr = ""
        mock_result.returncode = 0
        mock_run.return_value = mock_result

        result = check_environment.check_nextflow()
        print(f"Result: {result.name}, Passed: {result.passed}, Message: {result.message}")

if __name__ == "__main__":
    test_check_nextflow_malformed_version()
