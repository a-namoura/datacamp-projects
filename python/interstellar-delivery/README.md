# Interstellar Delivery: Mastering Datetime in Python

A DataCamp Python project practising date and time manipulation with the standard-library `datetime` module.

## Functions
- `format_date(timestamp, datetime_format)`: formats a Unix timestamp using a supplied date format.
- `calculate_landing_time(rocket_launch_dt, travel_duration)`: adds a travel duration in days to a launch date and returns the estimated landing date.
- `days_until_delivery(expected_delivery_dt, current_dt)`: calculates the whole-day difference between two dates.

## Run
Python 3 is required; there are no third-party dependencies.

```bash
python interstellar_delivery.py
```

Example output in the original environment:

```text
30-12-2017
07-03-2023
10
```

**Note:** `datetime.fromtimestamp()` interprets Unix timestamps in the machine's local time zone, so the first date may differ across environments.

**Source:** [DataCamp](https://www.datacamp.com/).
