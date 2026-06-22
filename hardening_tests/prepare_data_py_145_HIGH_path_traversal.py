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

class TestPathTraversal(unittest.TestCase):
    @patch("scanpy.read_h5ad")
    def test_input_path_traversal(self, mock_read):
        """
        VERIFICATION: The script blocks path traversal for the input file.
        """
        traversal_path = "../../../etc/passwd"
        test_args = ["prepare_data.py", traversal_path, "output.h5ad"]

        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit) as cm:
                prepare_data.main()

            # Should exit with code 1
            self.assertEqual(cm.exception.code, 1)

            # sc.read_h5ad should NOT be called with the traversal path
            for call in mock_read.call_args_list:
                self.assertNotEqual(call[0][0], traversal_path)

    @patch("scanpy.read_h5ad")
    def test_output_path_traversal(self, mock_read):
        """
        VERIFICATION: The script blocks path traversal for the output file.
        """
        input_path = "valid.h5ad"
        traversal_path = "../../../var/www/html/shell.php"

        mock_adata = MagicMock()
        mock_adata.copy.return_value = mock_adata
        mock_adata.shape = (100, 100)
        mock_read.return_value = mock_adata

        test_args = ["prepare_data.py", input_path, traversal_path, "--no-filter"]

        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit) as cm:
                prepare_data.main()

            self.assertEqual(cm.exception.code, 1)
            # adata.write_h5ad should NOT be called with the traversal path
            mock_adata.write_h5ad.assert_not_called()

if __name__ == "__main__":
    unittest.main()
