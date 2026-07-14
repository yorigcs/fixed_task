A web server left an access log at `/app/access.log`. It's in the standard
Apache access-log format — one request per line, for example:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

The first whitespace-separated field on each line is the client IP address, and
the quoted section holds the HTTP method followed by the requested path (here,
`/index.html`).

Please read through the whole log and write a summary as a single JSON object to
`/app/report.json`, containing exactly these keys:

- `total_requests` (integer): how many request lines are in the log.
- `unique_ips` (integer): how many distinct client IP addresses appear.
- `top_path` (string): the path that was requested most often, counting every
  request regardless of its HTTP status code.

You're done when:

1. `/app/report.json` exists and holds a single valid JSON object.
2. `total_requests` equals the number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
