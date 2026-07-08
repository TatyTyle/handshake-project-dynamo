# Task

Parse the Apache-style access log at `/app/access.log` and create a JSON summary
report at `/app/report.json`.

The report must be valid JSON with exactly these fields:

- `total_requests`: the total number of non-empty log lines.
- `unique_ips`: the number of distinct client IP addresses.
- `top_path`: the request path that appears most often in the log.

## Success Criteria

1. Create `/app/report.json`.
2. The file must contain valid JSON.
3. The JSON object must contain exactly the keys `total_requests`, `unique_ips`,
   and `top_path`.
4. `total_requests` must be `6`.
5. `unique_ips` must be `3`.
6. `top_path` must be `"/index.html"`.