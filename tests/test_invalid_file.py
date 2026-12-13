import subprocess
import sys



def test_invalid_file():
    log_index = "3042934851"
    art_file = "file_does_not_exist.txt"
    result = subprocess.run(
        [sys.executable, "-m", "coverage", "run", "--parallel-mode", "src/rb5189_sscs_assignment/main.py", "--inclusion", log_index, "--artifact", art_file],
        capture_output=True,
        text=True,
    )
    output = result.stdout

    assert output == "Invalid file path\n"
