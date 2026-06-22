import sys
import os
import time
import threading
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add the script's directory to sys.path
sys.path.insert(0, str(Path('bio-research/skills/nextflow-development/scripts/utils').absolute()))

import ncbi_utils

def test_rate_limit_race():
    print("Testing NCBI rate limit race condition:")

    # We want to see if multiple threads can pass the rate limit simultaneously
    # without enough delay between them.

    # Reset last request time
    ncbi_utils._last_ncbi_request_time = 0

    pass_times = []

    def worker():
        ncbi_utils._rate_limit_ncbi()
        pass_times.append(time.time())

    threads = [threading.Thread(target=worker) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    pass_times.sort()
    diffs = [pass_times[i+1] - pass_times[i] for i in range(len(pass_times)-1)]

    print(f"Pass times: {pass_times}")
    print(f"Time differences: {diffs}")

    min_delay = ncbi_utils._NCBI_MIN_DELAY
    failures = [d for d in diffs if d < min_delay * 0.8] # Allowing some slack for execution

    if failures:
        print(f"FAILURE: {len(failures)} requests passed without sufficient delay. Race condition confirmed.")
    else:
        print("SUCCESS: Rate limiting seems robust (unexpected if not thread-safe).")

if __name__ == "__main__":
    test_rate_limit_race()
