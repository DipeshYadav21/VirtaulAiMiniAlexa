"""Current date and time utilities using Python's standard library."""

from datetime import datetime


def get_current_date():
    """Return the current system date in a readable format."""
    return datetime.now().strftime("%A, %d %B %Y")


def get_current_time():
    """Return the current system time in 12-hour format."""
    return datetime.now().strftime("%I:%M:%S %p")
