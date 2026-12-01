import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


def snapshot(ms, online, size=(1280, 720)):
    return {"ms": ms, "http_status": 200, "headers": {
        "x-UStreamer-Online": str(online).lower(),
        "X-UStreamer-Width": str(size[0]), "X-UStreamer-Height": str(size[1])}}


class StreamTimelineTests(unittest.TestCase):
    def replay(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "snapshots.jsonl"
            source.write_text("\n".join(map(json.dumps, rows)))
            return subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("stream_recovery.py")),
                                   str(source)], capture_output=True, text=True)

    def test_fallback_frame_is_offline_and_resolution_change_is_recorded(self):
        result = self.replay([snapshot(0, True), snapshot(100, False), snapshot(200, False),
                              snapshot(250, True, (1920, 1080))])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["outages"], [
            {"offline_ms": 100, "online_ms": 250, "elapsed_ms": 150,
             "previous_size": [1280, 720], "recovered_size": [1920, 1080], "transport_errors": 0}])

    def test_http_failure_does_not_prove_source_loss(self):
        result = self.replay([snapshot(0, True), {"ms": 50, "http_status": 503},
                              snapshot(100, False), {"ms": 200, "http_status": 503}])
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["http_error_count"], 2)
        self.assertEqual(report["outages"][0]["offline_ms"], 100)
        self.assertIsNone(report["outages"][0]["online_ms"])


if __name__ == "__main__":
    unittest.main()
