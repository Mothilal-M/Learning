# Daily automated repository check-in

GitHub Actions runs this check-in in the cloud at 21:07 IST every day, with a
22:07 IST retry. The second run skips if the date already appears in the log.
Your laptop does not need to be on. You can also run the workflow manually.

The workflow appends one clearly automated entry to `automation/daily-checkins.md`.
Commits use Mothilal M as author and GitHub Actions as committer. Both timestamps
record the actual current instant with the India offset; no commits are backdated.
These log entries do not claim that manual coding or learning happened that day.
Only the log is updated by scheduled runs; existing source code is untouched.

No personal access token or additional secret is stored. The workflow uses its
short-lived GitHub token with repository contents permission. It does not run on
pull requests. Its checkout dependency is pinned to an immutable release commit.

GitHub scheduled runs can be delayed or dropped during service load, so a strict
midnight guarantee is not possible. Check the Actions tab if a run fails. GitHub
may disable schedules in public repositories after 60 days without activity;
check that the workflow remains enabled if the repository becomes inactive.

To stop: disable `Daily automated check-in` in the repository's Actions tab.
To test locally without making network calls:

    python -B -m unittest discover -s automation -p test_daily_checkin.py -v
