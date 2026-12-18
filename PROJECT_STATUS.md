# Verification notes

The production model passes all nine tests in test_line.py. Run them with
`python3 -m unittest -v`. The browser runs its own simulation. For local
trace export use the Python server described in README.md.

The monitoring files are provided for local setup. Live Docker, InfluxDB
and Grafana operation has not been verified here. The Golden Pen and
pancake merges are examples from the linked reference repository.
