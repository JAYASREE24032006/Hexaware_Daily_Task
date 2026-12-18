from datetime import timedelta


def next_working_day(current_date, holidays):
    day = current_date + timedelta(days=1)
    holidays = set(holidays)
    while day.weekday() >= 5 or day.date() in holidays:
        day += timedelta(days=1)
    return day
