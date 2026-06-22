import sys
from pathlib import Path
import anndata as ad
import numpy as np
import pandas as pd

# Add the script's directory to sys.path
sys.path.insert(0, str(Path('bio-research/skills/single-cell-rna-qc/scripts').absolute()))

import qc_core

def test_qc_core_empty_adata():
    # Create an empty AnnData
    adata = ad.AnnData(obs=pd.DataFrame(), var=pd.DataFrame())

    print("Testing calculate_qc_metrics with empty AnnData:")
    try:
        qc_core.calculate_qc_metrics(adata)
        print("calculate_qc_metrics executed.")
    except Exception as e:
        print(f"calculate_qc_metrics failed: {e}")

    print("\nTesting detect_outliers_mad with empty AnnData:")
    try:
        # This is expected to fail or behave incorrectly if n_obs is 0
        qc_core.detect_outliers_mad(adata, 'pct_counts_mt', 3)
    except Exception as e:
        print(f"detect_outliers_mad failed as expected: {e}")

if __name__ == "__main__":
    test_qc_core_empty_adata()
