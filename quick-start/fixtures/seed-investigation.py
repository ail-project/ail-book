"""Seed the fictional investigation used by the AIL Book Quick Start."""

import argparse
from datetime import date
import os
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("learner", help="email address of an existing AIL training user")
    args = parser.parse_args()

    framework = Path.cwd()
    if not (framework / "configs/core.cfg").is_file():
        parser.error("Run this script from the configured AIL Framework checkout.")
    os.environ["AIL_HOME"] = str(framework)
    os.environ["AIL_BIN"] = str(framework / "bin")
    os.environ["AIL_FLASK"] = str(framework / "var/www")
    sys.path.insert(0, os.environ["AIL_BIN"])

    from lib import ail_users, Investigations

    learner = args.learner.strip().lower()
    organisation = ail_users.get_user_org(learner)
    if not organisation or not ail_users.is_in_role(learner, "user"):
        parser.error("Choose an existing training account with the User role and an organisation.")

    name = "AIL Book practice investigation"
    for investigation in Investigations.get_org_investigations_meta(organisation):
        if investigation["info"] == name:
            print(f"{name} already exists ({investigation['uuid']}).")
            return

    investigation_id, status = Investigations.api_add_investigation({
        "user_org": organisation,
        "user_id": learner,
        "name": name,
        "description": "Training exercise for two fictional reports about the same CVE reference.",
        "level": 2,  # My Organisation
        "date": date.today().isoformat(),
        "analysis": 0,  # Initial
        "tags": [],
    })
    if status != 200:
        parser.exit(1, f"AIL could not create the practice investigation ({status}): {investigation_id}\n")
    print(f"Created {name} ({investigation_id}).")


if __name__ == "__main__":
    main()
