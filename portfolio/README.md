# PiKVM video recovery timeline

This offline tool reads JSON Lines describing sampled GET /snapshot replies from the PiKVM streamer boundary. Each line has a monotonic integer time in milliseconds, an HTTP status, and response headers if the status is 200. It uses X-UStreamer-Online, X-UStreamer-Width and X-UStreamer-Height as decoded by [kvmd/clients/streamer.py](../kvmd/clients/streamer.py).

A 200 reply with an offline fallback image starts an outage. The next online image closes it and reports the observed duration and size. HTTP errors stay separate from observed signal loss. The bundled synthetic trace has a 150 ms observed gap with a resolution change. Measurement resolution depends on snapshot cadence and this tool does not read the V4L2 device or HID path.

## Replay

```text
python -B portfolio/stream_recovery.py portfolio/demo.jsonl
```

## Regression checks

```text
python -B -m unittest discover -s portfolio -v
```

Requires Python 3.10 or newer and its standard library. Run from the repository root. Exit codes are 0 for accepted evidence, 1 for a reported issue, and 2 for invalid or incomplete input.
