# Access Log Report

An Apache-style access log is in the working directory at `/app/access.log`.
Each line looks like:

    192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Parse the log and write a JSON summary to **`/app/report.json`** containing
exactly these three keys:

- `total_requests` — the total number of request lines in the log (integer)
- `unique_ips` — the number of distinct client IP addresses, i.e. the first
  whitespace-separated field on each line (integer)
- `top_path` — the request path that appears most often, taken from the request
  line inside the double quotes (e.g. `/index.html`) (string)

Example shape (values illustrative, not the answer):

    {"total_requests": 10, "unique_ips": 4, "top_path": "/home"}

## Success criteria

1. A report is saved at `/app/report.json` and is valid JSON.
2. `total_requests` equals the number of request lines in the log.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` equals the most-requested path.