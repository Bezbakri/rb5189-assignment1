# Python Rekor Monitor Template

Assignment code for NYU CS-GY 9223 Software Supply Chain Security.

This program allows you to verify Rekor Transparency logs. You can check if a certain file matches a Rekor log index, get the latest checkpoint, or verify the consistency of a given checkpoint with the latest checkpoint.

## Installation:

Install all the project dependancies with ``poetry install``

## Usage:

```
usage: main.py [-h] [-d] [-c] [--inclusion INCLUSION] [--artifact ARTIFACT] [--consistency] [--tree-id TREE_ID]
               [--tree-size TREE_SIZE] [--root-hash ROOT_HASH]

Rekor Verifier

options:
  -h, --help            show this help message and exit
  -d, --debug           Debug mode
  -c, --checkpoint      Obtain latest checkpoint from Rekor Server public instance
  --inclusion INCLUSION
                        Verify inclusion of an entry in the Rekor Transparency Log using log index and artifact
                        filename. Usage: --inclusion 126574567
  --artifact ARTIFACT   Artifact filepath for verifying signature
  --consistency         Verify consistency of a given checkpoint with the latest checkpoint.
  --tree-id TREE_ID     Tree ID for consistency proof
  --tree-size TREE_SIZE
                        Tree size for consistency proof
  --root-hash ROOT_HASH
                        Root hash for consistency proof
```

Functions:

- main.get_log_entry(log_index, debug=False): Gets the Rekor log entry given the log index
- main.inclusion(log_index, artifact_filepath, debug=False): Given the Rekor log index and artifact file path, verifies if the given file matches the file on Rekor
- main.get_latest_checkpoint(debug=False): Gets the latest checkpoint from Rekor
- main.consistency(prev_checkpoint, debug=False): Given a dictionary of the previous checkpoint (with TreeID: str, TreeSize: int, and rootHash: str), checks if it is consistent with the latest checkpoint in Rekor


## Development Instructions

In order to add features to this project, please create a fork and use a pull request in order to push changes to the project.

[![Build](https://github.com/Bezbakri/rb5189-assignment1/actions/workflows/cd.yml/badge.svg)](https://github.com/Bezbakri/rb5189-assignment1/actions/workflows/cd.yml)

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/Bezbakri/rb5189-assignment1/badge)](https://scorecard.dev/viewer/?uri=github.com/Bezbakri/rb5189-assignment1)

[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18126/badge)](https://www.bestpractices.dev/projects/18126)