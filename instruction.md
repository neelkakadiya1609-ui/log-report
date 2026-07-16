# Parse Access Logs and Generate Summary Report

You are given an Apache-style access log located at `/app/access.log`. Analyze the network traffic logs to parse and calculate the traffic metrics.

Write a script or program to analyze the contents of the log and output the structured findings into a JSON file located at `/app/out.json`.

### Success Criteria

1. **Output Location**: Generate a valid JSON file exactly at `/app/out.json`.
2. **Total Requests**: The JSON file must contain a key `"total_requests"` containing the exact integer count of all requests in the log file (exactly 10 requests).
3. **Unique IPs**: The JSON file must contain a key `"unique_ips"` containing the exact integer count of unique client IP addresses (exactly 4 unique IPs).
4. **Popular Page**: The JSON file must contain a key `"popular_path"` containing the string of the most frequently requested path (exactly `"/index.html"`).

### Example JSON Format

Your output at `/app/out.json` must be structured exactly like this:

```json
{
  "total_requests": 10,
  "unique_ips": 4,
  "popular_path": "/index.html"
}