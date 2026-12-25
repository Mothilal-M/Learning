"""Convert an aware instant to a calendar date in an explicit timezone.

Run this file directly to check the midnight boundary examples.
"""
from datetime import date, datetime, timedelta, timezone, tzinfo


def calendar_date(instant: datetime, target_zone: tzinfo) -> date:
    """Return the date in target_zone; reject ambiguous naive datetimes."""
    if instant.utcoffset() is None:
        raise ValueError("instant must include a timezone")
    return instant.astimezone(target_zone).date()


def _self_test() -> None:
    india = timezone(timedelta(hours=5, minutes=30))
    before_midnight = datetime(2026, 12, 24, 18, 29, 59, tzinfo=timezone.utc)
    at_midnight = datetime(2026, 12, 24, 18, 30, tzinfo=timezone.utc)
    assert calendar_date(before_midnight, india) == date(2026, 12, 24)
    assert calendar_date(at_midnight, india) == date(2026, 12, 25)

    west = timezone(timedelta(hours=-8))
    instant = datetime(2026, 12, 25, 2, tzinfo=timezone.utc)
    assert calendar_date(instant, west) == date(2026, 12, 24)
    assert calendar_date(instant, timezone.utc) == date(2026, 12, 25)
    assert calendar_date(at_midnight.astimezone(india), india) == date(2026, 12, 25)

    try:
        calendar_date(datetime(2026, 12, 25, 12), india)
    except ValueError:
        pass
    else:
        raise AssertionError("naive datetimes must be rejected")
    print("All calendar date checks passed.")


if __name__ == "__main__":
    _self_test()
