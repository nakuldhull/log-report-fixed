# Task

You are given an Apache-style access log located at:

/app/access.log

Create a JSON report at:

/app/report.json

The report must contain the following fields:

1. total_requests
   - Total number of log entries in the access log.

2. unique_ips
   - Number of unique client IP addresses.

3. top_path
   - The most frequently requested URL path.

Example output format:

{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}

# Success Criteria

1. A file named `/app/report.json` is created.
2. The file contains valid JSON.
3. `total_requests` is correct.
4. `unique_ips` is correct.
5. `top_path` is correct.