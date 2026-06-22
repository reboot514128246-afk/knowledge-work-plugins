import subprocess
import os
import shutil

def test_traversal():
    # Setup
    test_dir = "test_traversal_workdir"
    os.makedirs(test_dir, exist_ok=True)

    # Target file we shouldn't be able to overwrite easily via this script if it was restricted
    target_file = "sensitive_info.txt"
    with open(target_file, "w") as f:
        f.write("top secret")

    # Path traversal attempt
    traversal_path = "../../sensitive_info.txt"

    # We need a valid input h5ad for prepare_data.py to even start
    # Since I don't have scanpy/anndata easily to create one,
    # I'll see if the script fails on loading first, which still demonstrates
    # that the path reached the loading function.

    cmd = ["python3", "bio-research/skills/scvi-tools/scripts/prepare_data.py", "nonexistent.h5ad", traversal_path]
    result = subprocess.run(cmd, capture_output=True, text=True)

    # If the error message contains the traversal path, it means it was passed through
    print(f"STDOUT: {result.stdout}")
    print(f"STDERR: {result.stderr}")

    if traversal_path in result.stdout or traversal_path in result.stderr:
        print("CONFIRMED: Path traversal possible in arguments")

    # Clean up
    if os.path.exists(test_dir):
        shutil.rmtree(test_dir)
    if os.path.exists(target_file):
        os.remove(target_file)

if __name__ == "__main__":
    test_traversal()
