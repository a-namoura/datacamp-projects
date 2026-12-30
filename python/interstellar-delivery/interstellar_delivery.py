from datetime import datetime, timedelta

# Function 1: Format timestamp
def format_date(timestamp, datetime_format):
    date = datetime.fromtimestamp(timestamp)
    return date.strftime(datetime_format)


# Function 2: Calculate estimated Mars landing time
def calculate_landing_time(rocket_launch_dt, travel_duration):
    landing_date = rocket_launch_dt + timedelta(days=travel_duration)
    return landing_date.strftime("%d-%m-%Y")


# Function 3: Calculate days until package delivery
def days_until_delivery(expected_delivery_dt, current_dt):
    days_remaining = expected_delivery_dt - current_dt
    return days_remaining.days


# Test functions
print(format_date(1514665153, "%d-%m-%Y"))
print(calculate_landing_time(datetime(2023, 2, 15), 20))
print(days_until_delivery(datetime(2023, 2, 15), datetime(2023, 2, 5)))
