# Retrospective entry for December 24, 2026

Recorded on December 25, 2026 in Asia/Kolkata.

This entry was created after the missed day to restore the contribution calendar.
Its author date is intentionally set to December 24; its committer date records
the actual creation time. It does not claim that work occurred on December 24.

## Learning note: calendar dates and instants

A timestamp includes both a clock time and a UTC offset.
2026-12-24T12:00:00+05:30 and 2026-12-24T06:30:00Z describe the same instant.
Near midnight, converting between UTC and a local offset can change the date.

To inspect both Git dates, run:

    git show --no-patch --format=fuller HEAD
