# Daily automated repository check-in

Active mechanism: a ChatGPT cloud task named Daily GitHub check-in uses the
connected GitHub app to create one file in automation/checkins/YYYY-MM-DD.md.
It runs at 21:07 IST with a duplicate-safe retry at 22:07 IST. The task verifies
the current IST date and checks the exact file path before creating a file.
The laptop does not need to be on. A separate cloud reminder runs at 23:00 IST.

Entries are explicitly automated check-ins and do not claim manual coding.
GitHub supplies current commit timestamps; the task never backdates commits,
rewrites history, or modifies existing source files. Successful or already
completed runs stay quiet; failures requiring attention should be reported.

The connector write path was tested successfully during setup. A future
scheduled run has not yet been verified. Scheduling and service availability
are not an absolute guarantee, so keep the reminder and check failures.

The GitHub Actions fallback workflow is disabled: its first hosted run was
blocked by a GitHub account billing lock before a job could start. Its script
and tests remain here as an optional fallback; they are not the active schedule.
The checkout dependency is pinned to an immutable release commit. Do not enable
both mechanisms unless their duplicate handling is coordinated.

To stop automatic commits, pause Daily GitHub check-in in ChatGPT scheduled tasks.
To stop the reminder, pause GitHub streak reminder separately.

Optional fallback script tests (no network calls):

    python -B -m unittest discover -s automation -p test_daily_checkin.py -v
