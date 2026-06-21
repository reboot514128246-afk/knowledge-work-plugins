import pytest
import sys
from pathlib import Path

# Add script dirs to path
script_dir = Path(__file__).parent.parent / "bio-research" / "skills" / "nextflow-development" / "scripts"
sys.path.append(str(script_dir))
sys.path.append(str(script_dir / "utils"))

from validators import validate_samplesheet

def test_validate_samplesheet_empty():
    config = {"samplesheet": {"columns": []}}
    result = validate_samplesheet([], "rnaseq", config=config)
    assert not result.valid
    assert "Samplesheet is empty" in result.errors[0]

def test_validate_samplesheet_unknown_pipeline():
    result = validate_samplesheet([{"sample": "S1"}], "unknown_pipeline")
    assert not result.valid
    assert "Unknown pipeline" in result.errors[0]

def test_validate_samplesheet_missing_column():
    # Mock config loading by providing a config dict
    config = {
        "samplesheet": {
            "columns": [
                {"name": "sample", "required": True},
                {"name": "fastq_1", "required": True}
            ]
        }
    }

    rows = [{"sample": "S1"}] # missing fastq_1
    result = validate_samplesheet(rows, "rnaseq", config=config)
    assert not result.valid
    assert "Missing required column 'fastq_1'" in result.errors[0]
