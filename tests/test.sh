#!/bin/bash
# Install test-only dependencies at runtime
pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

# Ensure the logs directory exists for Harbor validation
mkdir -p /logs/verifier

# Run pytest and write the CTRF report
pytest /tests/test_outputs.py -v --json-ctrf=/logs/verifier/ctrf.json

if [ $? -eq 0 ]; then
  echo 1.0 > /logs/verifier/reward.txt
else
  echo 0.0 > /logs/verifier/reward.txt
fi