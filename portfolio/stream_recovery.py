"""Summarize PiKVM video recovery from recorded HTTP snapshot metadata."""
import argparse
import json
from pathlib import Path
import sys


def replay(rows):
    outages, resolution_changes = [], []
    outage = None
    size = None
    errors = 0
    previous_ms = -1
    for row in rows:
        ms, status = row["ms"], row["http_status"]
        if type(ms) is not int or ms <= previous_ms or type(status) is not int or not 100 <= status <= 599:
            raise ValueError("expected increasing integer ms and a valid HTTP status")
        previous_ms = ms
        if status != 200:
            errors += 1
            if outage is not None:
                outage["transport_errors"] += 1
            continue
        headers = {key.lower(): value for key, value in row["headers"].items()}
        online = headers["x-ustreamer-online"]
        if online not in ("true", "false"):
            raise ValueError("invalid X-UStreamer-Online value")
        if online == "false":
            if outage is None:
                outage = {"offline_ms": ms, "online_ms": None, "elapsed_ms": None,
                          "previous_size": size, "recovered_size": None, "transport_errors": 0}
                outages.append(outage)
            continue
        new_size = [int(headers["x-ustreamer-width"]), int(headers["x-ustreamer-height"])]
        if min(new_size) <= 0:
            raise ValueError("online snapshot dimensions must be positive")
        if outage is not None:
            outage.update(online_ms=ms, elapsed_ms=ms - outage["offline_ms"], recovered_size=new_size)
            outage = None
        elif size is not None and size != new_size:
            resolution_changes.append({"ms": ms, "previous_size": size, "size": new_size})
        size = new_size
    if previous_ms < 0:
        raise ValueError("expected at least one snapshot record")
    return {"outages": outages, "resolution_changes": resolution_changes,
            "http_error_count": errors, "unresolved": outage is not None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    try:
        lines = args.capture.read_text(encoding="utf-8").splitlines()
        report = replay(json.loads(line) for line in lines if line.strip())
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(report["unresolved"] or report["http_error_count"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
