import sys
import os
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add the script's directory to sys.path
sys.path.insert(0, str(Path('bio-research/skills/nextflow-development/scripts').absolute()))

import sra_geo_fetch

def test_path_traversal_info():
    # Target a sensitive path (mocked)
    traversal_path = "hardening_tests/traversal_test.json"
    if os.path.exists(traversal_path):
        os.remove(traversal_path)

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
            try:
                sra_geo_fetch.main()
            except SystemExit:
                pass

    if os.path.exists(traversal_path):
        print(f"FAILURE: File was created at {traversal_path}. Path traversal successful.")
        # Cleanup
        os.remove(traversal_path)
    else:
        print("SUCCESS: File was not created (unexpected for this test).")

if __name__ == "__main__":
    test_path_traversal_info()
