from datetime import datetime, timedelta

def add_weekdays(start_date, num_days):
    current_weekday = start_date
    while num_days > 0:
        current_weekday += timedelta(days=1)
        i