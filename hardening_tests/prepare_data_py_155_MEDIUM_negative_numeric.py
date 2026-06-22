import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Mock modules before importing the script
mock_scanpy = MagicMock()
sys.modules["scanpy"] = mock_scanpy
mock_numpy = MagicMock()
sys.modules["numpy"] = mock_numpy
mock_model_utils = MagicMock()
sys.modules["model_utils"] = mock_model_utils

# Add the script directory to sys.path
script_dir = os.path.abspath("bio-research/skills/scvi-tools/scripts")
if script_dir not in sys.path:
    sys.path.insert(0, script_dir)

import prepare_data

class TestNumericValidation(unittest.TestCase):
    @patch("scanpy.read_h5ad")
    @patch("prepare_data.prepare_data")
    def test_negative_hvg_count(self, mock_prepare, mock_read):
        """
        VERIFICATION: The script blocks negative values for numeric parameters.
        """
        test_args = ["prepare_data.py", "input.h5ad", "output.h5ad", "--n-hvgs", "-1"]

        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit) as cm:
                prepare_data.main()

            self.assertEqual(cm.exception.code, 1)
            # prepare_data should NOT be called
            mock_prepare.assert_not_called()

if __name__ == "__main__":
    unittest.main()
