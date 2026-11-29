"""Queue the fictional Telegram messages used in the AIL Book."""

import base64
from datetime import datetime
import gzip
import os
from pathlib import Path
import sys


TRAINING_CHAT = {"id": "-1009000000042", "name": "AIL Book Search Training"}
BULLETIN_CHAT = {"id": "-1009000000043", "name": "Harbor Notes Training Bulletin"}
ANALYST = {"id": "9000000000042", "username": "ail_book_demo_learner", "firstname": "Training Analyst"}
REVIEWER = {"id": "9000000000043", "username": "ail_book_demo_reviewer", "firstname": "Training Reviewer"}
EDITOR = {"id": "9000000000044", "username": "ail_book_demo_editor", "firstname": "Bulletin Editor"}
BULLETIN = "Harbor Notes handover. The fictional review pack is ready for the next shift."

SEARCH_MESSAGES = (
    ("2026-04-21T10:15:00+00:00", "Lighthouse exercise opens. Review the fictional Harbor Notes inventory."),
    ("2026-04-22T10:15:00+00:00", "Lighthouse exercise update. The fictional Harbor Notes review is complete."),
    ("2026-04-22T11:15:00+00:00", "Training logistics. The next meeting is on Thursday."),
)


def message(chat, sender, message_id, sent_at, content, **context):
    timestamp = int(datetime.fromisoformat(sent_at).timestamp())
    data = base64.b64encode(gzip.compress(content.encode("utf-8"), mtime=0)).decode("ascii")
    return {
        "source": "ail_feeder_telegram",
        "timestamp": timestamp,
        "data": data,
        "meta": {
            "type": "message",
            "id": str(message_id),
            "date": {"timestamp": timestamp},
            "network": "ail-book-training",
            "chat": chat,
            "sender": sender,
            **context,
        },
    }


def main():
    framework = Path.cwd()
    if not (framework / "configs/core.cfg").is_file():
        raise SystemExit("Run this script from the configured AIL Framework checkout.")
    os.environ["AIL_HOME"] = str(framework)
    os.environ["AIL_BIN"] = str(framework / "bin")
    sys.path.insert(0, os.environ["AIL_BIN"])

    from importer.FeederImporter import add_json_feeder_to_queue

    records = [
        message(TRAINING_CHAT, ANALYST, ordinal, sent_at, content)
        for ordinal, (sent_at, content) in enumerate(SEARCH_MESSAGES, start=1)
    ]
    records.extend([
        message(TRAINING_CHAT, REVIEWER, 4, "2026-04-22T10:20:00+00:00",
                "The review note is now in the handover pack.", reply_to={"message_id": "2"}),
        message(BULLETIN_CHAT, EDITOR, 1, "2026-04-22T09:00:00+00:00", BULLETIN),
        message(TRAINING_CHAT, REVIEWER, 5, "2026-04-22T10:30:00+00:00", BULLETIN,
                forward={"chat": BULLETIN_CHAT, "channel_post": 1}),
    ])
    for record in records:
        add_json_feeder_to_queue(record)
    print(f"Queued {len(records)} fictional Telegram messages for AIL to import and index.")


if __name__ == "__main__":
    main()
