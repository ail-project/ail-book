"""Queue the fictional Matrix messages for the AIL Book search exercise."""

import base64
from datetime import datetime
import gzip
import os
from pathlib import Path
import sys


MESSAGES = (
    ("2026-04-21T10:15:00+00:00", "Lighthouse exercise opens. Review the fictional Harbor Notes inventory."),
    ("2026-04-22T10:15:00+00:00", "Lighthouse exercise update. The fictional Harbor Notes review is complete."),
    ("2026-04-22T11:15:00+00:00", "Training logistics. The next meeting is on Thursday."),
)


def main():
    framework = Path.cwd()
    if not (framework / "configs/core.cfg").is_file():
        raise SystemExit("Run this script from the configured AIL Framework checkout.")
    os.environ["AIL_HOME"] = str(framework)
    os.environ["AIL_BIN"] = str(framework / "bin")
    sys.path.insert(0, os.environ["AIL_BIN"])

    from importer.FeederImporter import add_json_feeder_to_queue

    for ordinal, (sent_at, content) in enumerate(MESSAGES, start=1):
        timestamp = int(datetime.fromisoformat(sent_at).timestamp())
        data = base64.b64encode(gzip.compress(content.encode("utf-8"), mtime=0)).decode("ascii")
        add_json_feeder_to_queue({
            "source": "ail_feeder_matrix",
            "timestamp": timestamp,
            "data": data,
            "meta": {
                "type": "message",
                "id": f"$ail-book-search-{ordinal}",
                "date": {"timestamp": timestamp},
                "network": "ail-book-training",
                "address": "matrix.example.org",
                "chat": {"id": "!ail-book-search:matrix.example.org", "name": "AIL Book Search Training"},
                "sender": {"id": "@learner:matrix.example.org", "firstname": "Training Analyst"},
            },
        })
    print(f"Queued {len(MESSAGES)} fictional Matrix messages for AIL to import and index.")


if __name__ == "__main__":
    main()
