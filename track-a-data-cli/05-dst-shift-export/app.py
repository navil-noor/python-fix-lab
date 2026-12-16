from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def bucket_by_local_day(timestamps: list[str], tz_name: str) -> dict[str, list[str]]:
    """Group ISO-8601 timestamps by their local YYYY-MM-DD day in tz_name."""
    # Validate timezone name early
    _ = ZoneInfo(tz_name)
    buckets: dict[str, list[str]] = {}

    for ts in timestamps:
        dt = datetime.fromisoformat(ts)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)

        # BUG: Buckets by UTC date instead of converting to local tz_name
        day_key = dt.astimezone(timezone.utc).date().isoformat()
        buckets.setdefault(day_key, []).append(ts)

    for key in buckets:
        buckets[key].sort()

    return buckets
