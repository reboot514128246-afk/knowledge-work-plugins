import sys
import os
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add the script's directory to sys.path
sys.path.insert(0, str(Path('bio-research/skills/nextflow-development/scripts').absolute()))

import sra_geo_fetch

def test_path_traversal_info():
    print("Testing path traversal prevention in info command:")
    # Target a sensitive path (mocked)
    traversal_path = "hardening_tests/../traversal_test.json"

    # Mock ncbi_utils to avoid network calls
    with patch('sra_geo_fetch.fetch_geo_metadata') as mock_geo, \
         patch('sra_geo_fetch.fetch_sra_study_accession') as mock_sra, \
         patch('sra_geo_fetch.fetch_sra_run_info_detailed') as mock_run, \
         patch('sra_geo_fetch.check_network_access') as mock_net:

        mock_geo.return_value = {'title': 'Test', 'organism': 'Human', 'n_samples': 1}
        mock_sra.return_value = 'SRP123'
        mock_run.return_value = []
        mock_net.return_value = (True, "OK")

        # Call main with traversal path
        test_args = ['sra_geo_fetch.py', 'info', 'GSE123', '--output-json', traversal_path]
        with patch.object(sys, 'argv', test_args):
            # This should now print an error and return 1, instead of creating the file
            try:
                result = sra_geo_fetch.main()
                if result == 1:
                    print("SUCCESS: Path traversal blocked (returned 1).")
                else:
                    print(f"FAILURE: Command returned {result} instead of 1.")
            except Exception as e:
                print(f"EXCEPTION: {e}")

    # Check if the file was created (it shouldn't be)
    if os.path.exists("traversal_test.json"):
        print("FAILURE: File was created at traversal_test.json. Path traversal successful.")
        os.remove("traversal_test.json")
    elif os.path.exists("hardening_tests/../traversal_test.json"):
        print("FAILURE: File was created. Path traversal successful.")
    else:
        print("SUCCESS: File was not created.")

if __name__ == "__main__":
    test_path_traversal_info()
