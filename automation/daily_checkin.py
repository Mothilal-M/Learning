"""Publish one explicitly automated check-in per calendar day in India."""
import base64
from datetime import datetime, timedelta, timezone
import json
import os
from urllib.error import HTTPError
from urllib.request import Request, urlopen

REPOSITORY = "Mothilal-M/Learning"
PATH = "automation/daily-checkins.md"
INDIA = timezone(timedelta(hours=5, minutes=30))
HEADER = "# Automated daily check-ins\n\nThese entries are scheduled repository check-ins, not claims of manual coding.\nDates use Asia/Kolkata; timestamps are never backdated.\n\n| Date (IST) | Activity |\n| --- | --- |\n"


def api(method, path, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    request = Request(
        "https://api.github.com/repos/" + REPOSITORY + "/" + path,
        data=data,
        method=method,
        headers={
            "Authorization": "Bearer " + os.environ["GH_TOKEN"],
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "Learning-daily-checkin",
        },
    )
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def check_in(now=None):
    instant = datetime.now(INDIA) if now is None else now
    if instant.utcoffset() is None:
        raise ValueError("now must be timezone-aware")
    instant = instant.astimezone(INDIA)
    day = instant.date().isoformat()
    marker = "| " + day + " |"
    for attempt in range(3):
        try:
            current = api("GET", "contents/" + PATH + "?ref=main")
        except HTTPError as error:
            if error.code != 404:
                raise
            current = None
        text = HEADER if current is None else base64.b64decode(current["content"]).decode("utf-8")
        if any(line.startswith(marker) for line in text.splitlines()):
            print("Check-in already exists for " + day + " IST; skipping.")
            return False
        updated = text.rstrip("\n") + "\n" + marker + " Automated repository check-in |\n"
        payload = {
            "message": "chore: automated daily check-in (" + day + " IST)",
            "content": base64.b64encode(updated.encode("utf-8")).decode("ascii"),
            "branch": "main",
            "author": {
                "name": "Mothilal M",
                "email": "mothilal044@gmail.com",
                "date": instant.isoformat(),
            },
            "committer": {
                "name": "github-actions[bot]",
                "email": "41898282+github-actions[bot]@users.noreply.github.com",
                "date": instant.isoformat(),
            },
        }
        if current is not None:
            payload["sha"] = current["sha"]
        try:
            result = api("PUT", "contents/" + PATH, payload)
        except HTTPError as error:
            if error.code == 409 and attempt < 2:
                continue
            raise
        print("Created check-in: " + result["commit"]["html_url"])
        return True
    raise RuntimeError("Could not publish check-in")


if __name__ == "__main__":
    check_in()
