import sys
import json
from jsonschema import validate
import subprocess
import sys


checkpoint_schema = {
    "type": "object",
    "properties": {
        "inactiveShards": {"type": "array"},
        "rootHash": {"type": "string"},
        "signedTreeHead": {"type": "string"},
        "treeID": {"type": "string"},
        "treeSize": {"type": "integer"},
    },
    "required": ["inactiveShards", "rootHash", "signedTreeHead", "treeID", "treeSize"],
}


def test_checkpoint():
    result = subprocess.run([sys.executable, "-m", "coverage", "run", "--parallel-mode", "src/rb5189_sscs_assignment/main.py", "-c"], capture_output=True, text=True)
    output = result.stdout
    data = json.loads(output)

    validate(instance=data, schema=checkpoint_schema)
