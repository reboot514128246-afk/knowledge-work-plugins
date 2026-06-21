import pytest
import sys
from pathlib import Path

# Add script dirs to path
script_dir = Path(__file__).parent.parent / "data" / "skills" / "data-context-extractor" / "scripts"
sys.path.append(str(script_dir))

from package_data_skill import validate_skill

def test_validate_skill_missing_file(tmp_path):
    # Empty directory
    valid, message = validate_skill(tmp_path)
    assert not valid
    assert "Missing SKILL.md" in message

def test_validate_skill_missing_frontmatter(tmp_path):
    skill_md = tmp_path / "SKILL.md"
    skill_md.write_text("# Just content, no frontmatter")
    valid, message = validate_skill(tmp_path)
    assert not valid
    assert "missing YAML frontmatter" in message

def test_validate_skill_missing_fields(tmp_path):
    skill_md = tmp_path / "SKILL.md"
    skill_md.write_text("---\nname: Test Skill\n---")
    valid, message = validate_skill(tmp_path)
    assert not valid
    assert "missing 'description'" in message

def test_validate_skill_placeholders(tmp_path):
    skill_md = tmp_path / "SKILL.md"
    skill_md.write_text("---\nname: Test Skill\ndescription: A test skill\n---\nHello [PLACEHOLDER]")
    valid, message = validate_skill(tmp_path)
    assert not valid
    assert "contains unfilled placeholder text" in message

def test_validate_skill_valid(tmp_path):
    skill_md = tmp_path / "SKILL.md"
    skill_md.write_text("---\nname: Test Skill\ndescription: A test skill\n---\nHello world")
    valid, message = validate_skill(tmp_path)
    assert valid
    assert "Validation passed" in message
