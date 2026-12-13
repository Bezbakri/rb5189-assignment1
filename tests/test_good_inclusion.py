import subprocess
import sys

def test_good_inclusion():
    log_index = "3042934851"
    art_file = "artifact.md"
    result = subprocess.run(
        [sys.executable, "-m", "coverage", "run", "--parallel-mode", "src/rb5189_sscs_assignment/main.py", "--inclusion", log_index, "--artifact", art_file],
        capture_output=True,
        text=True,
    )
    output = result.stdout

    assert output == "Offline verification successful\n"
