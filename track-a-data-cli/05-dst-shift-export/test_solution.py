from app import bucket_by_local_day


def test_late_evening_stays_on_local_day():
    # In Europe/Rome during CEST (+02:00), 2026-07-10T23:30:00+02:00 is 21:30 UTC
    timestamps = [
        "2026-07-10T23:30:00+02:00",
        "2026-07-10T10:00:00+02:00",
    ]
    grouped = bucket_by_local_day(timestamps, "Europe/Rome")

    assert list(grouped.keys()) == ["2026-07-10"]
    assert grouped["2026-07-10"] == [
        "2026-07-10T10:00:00+02:00",
        "2026-07-10T23:30:00+02:00",
    ]


def test_spring_forward_dst_transition():
    # Europe/Rome springs forward from 02:00 CET (+01:00) to 03:00 CEST (+02:00) on 2026-03-29
    timestamps = [
        "2026-03-29T00:30:00+01:00",
        "2026-03-29T03:15:00+02:00",
    ]
    grouped = bucket_by_local_day(timestamps, "Europe/Rome")

    assert grouped == {
        "2026-03-29": [
            "2026-03-29T00:30:00+01:00",
            "2026-03-29T03:15:00+02:00",
        ]
    }
