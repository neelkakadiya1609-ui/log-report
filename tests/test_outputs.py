import os
import json
import pytest

# Paths to evaluate
OUTPUT_PATH = "/app/out.json"

def load_output():
    assert os.path.exists(OUTPUT_PATH), f"Output file {OUTPUT_PATH} does not exist."
    with open(OUTPUT_PATH, "r") as f:
        return json.load(f)

def test_file_exists():
    """1. Verify that the output JSON file is generated at /app/out.json and is valid JSON."""
    data = load_output()
    assert isinstance(data, dict), "The output must be a JSON object."

def test_correct_request_count():
    """2. Verify that the total request count matches the logs exactly (the logs contain exactly 10 requests)."""
    data = load_output()
    assert "total_requests" in data, "Output is missing 'total_requests'."
    assert data["total_requests"] == 10, f"Expected 10 total requests, got {data['total_requests']}."

def test_correct_unique_ips():
    """3. Verify that the unique client IP count matches the logs exactly (the logs contain exactly 4 unique IPs)."""
    data = load_output()
    assert "unique_ips" in data, "Output is missing 'unique_ips'."
    assert data["unique_ips"] == 4, f"Expected 4 unique IPs, got {data['unique_ips']}."

def test_correct_popular_page():
    """4. Verify that the most popular page/path matches the logs exactly (the most requested path is '/index.html')."""
    data = load_output()
    assert "popular_path" in data, "Output is missing 'popular_path'."
    assert data["popular_path"] == "/index.html", f"Expected '/index.html', got {data['popular_path']}."