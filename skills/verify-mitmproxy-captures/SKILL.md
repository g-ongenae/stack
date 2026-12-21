---
name: verify-mitmproxy-captures
description: Verify that an expected HTTP(S) request from an application the user controls appears in existing local mitmproxy captures, and check its method and response status.
---

# Verify mitmproxy captures

Use the expected hostname, exact URL path without query, and a narrow time window with an explicit timezone. Compare the captured method and status with the expected values. Check that the host, path, and window identify the user's application before inspecting flows. Request any missing scope needed to distinguish the traffic.

Check the current user capture service and list recent native capture filenames and modification times.

```bash
systemctl --user show mitmproxy-capture.service -p LoadState -p ActiveState -p SubState
capture_dir="${XDG_STATE_HOME:-$HOME/.local/state}/mitmproxy"
find "$capture_dir" -maxdepth 1 -type f -name 'traffic-*.mitm' -printf '%T@ %p\n' |
  sort -nr | head -20
```

Select the smallest set of files likely to cover the event, including adjacent files if rotation may have split the window. File modification times guide selection. Request start timestamps determine matches.

Use the Python interpreter from the existing mitmproxy installation. If `python3` cannot import `mitmproxy`, resolve `mitmdump` with `readlink -f "$(command -v mitmdump)"` and inspect its first line for the interpreter if it is a Python launcher. Use that interpreter in the command below. Replace the example values and pass only the selected files. Keep sensitive URLs and paths out of command arguments and reports.

```bash
python3 - 'api.example.test' '/health' '2026-01-01T12:00:00+00:00' \
  '2026-01-01T12:05:00+00:00' "$capture_dir/traffic-example.mitm" <<'PY'
import sys
from datetime import datetime, timezone

from mitmproxy import http, io
from mitmproxy.exceptions import FlowReadException

host, path, start, end, *files = sys.argv[1:]
start, end = map(datetime.fromisoformat, (start, end))
if start.utcoffset() is None or end.utcoffset() is None or start >= end:
    sys.exit("Supply an increasing time window with explicit UTC offsets.")

incomplete = False
for index, filename in enumerate(files, start=1):
    try:
        with open(filename, "rb") as capture:
            for flow in io.FlowReader(capture).stream():
                if not isinstance(flow, http.HTTPFlow):
                    continue
                request = flow.request
                if request.host.lower() != host.lower() or request.path.partition("?")[0] != path:
                    continue
                timestamp = datetime.fromtimestamp(request.timestamp_start, timezone.utc)
                if start <= timestamp < end:
                    status = flow.response.status_code if flow.response is not None else "no response captured"
                    print(timestamp.isoformat(), request.method, status)
    except (OSError, FlowReadException):
        incomplete = True
        print(f"Could not fully read selected capture {index}.", file=sys.stderr)
sys.exit(int(incomplete))
PY
```

Report the matching method, status, and timestamp or count. Distinguish a matching request with no captured response from zero matches. Flag read errors as incomplete coverage. Keep headers, cookies, tokens, credentials, query strings, bodies, and unrelated flows out of tool output and reports.

The local proxy endpoint convention is `127.0.0.1:8080` from the application's network environment. If the request is missing, check service availability at the event time, capture coverage and rotation, timezone and target spelling, and whether the application used that endpoint. Check for proxy bypass rules, a different network namespace, or HTTPS trust or certificate pinning failures using scoped diagnostics. Treat zero matches as a result for the files and window inspected. Read existing captures only. Do not replay requests, change routing or certificate trust, or start, stop, or reconfigure the service.
