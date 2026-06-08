#!/usr/bin/env python3
import json
import sys
from collections import Counter


UPSTREAMS = {
    "model-large-01.ops.example.net:5180": "model-large-01",
    "model-large-02.ops.example.net:5180": "model-large-02",
    "model-large-03.ops.example.net:5180": "model-large-03",
    "model-large-04.ops.example.net:5180": "model-large-04",
}
ERRORS = {"500", "502", "503", "504"}


def drain_candidates(lines, threshold):
    failures = Counter()
    for line in lines:
        record = json.loads(line)
        status = str(record.get("status") or "")
        upstream_status = str(record.get("upstream_status") or "")
        if status not in ERRORS and upstream_status not in ERRORS:
            continue
        upstream_addr = str(record.get("upstream_addr") or "").split(",")[-1].strip()
        name = UPSTREAMS.get(upstream_addr)
        if name:
            failures[name] += 1
    return [(name, count) for name, count in failures.items() if count >= threshold]


if __name__ == "__main__":
    for name, count in drain_candidates(sys.stdin, int(sys.argv[1])):
        print(f"{name} {count}")
