from zoneinfo import ZoneInfo


def is_aware(timestamp):
    return (timestamp.tzinfo is not None
            and timestamp.utcoffset() is not None)


def convert_timezone(timestamp, target_timezone):
    if not is_aware(timestamp):
        raise ValueError("Timestamp must be timezone aware")
    return timestamp.astimezone(ZoneInfo(target_timezone))
