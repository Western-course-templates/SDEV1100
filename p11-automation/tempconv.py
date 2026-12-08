"""Temperature conversion helpers."""

FREEZING_F = 32.0


def c_to_f(celsius):
    """Convert Celsius to Fahrenheit, rounded to one decimal place."""
    return round(celsius * 9 / 5 + 32, 1)


def f_to_c(fahrenheit):
    """Convert Fahrenheit to Celsius, rounded to one decimal place."""
    return round((fahrenheit - 32) * 5 / 9, 1)


def describe(fahrenheit):
    """Describe a Fahrenheit temperature in one word."""
    if fahrenheit <= FREEZING_F:
        return "freezing"
    if fahrenheit < 60:
        return "cool"
    if fahrenheit < 85:
        return "warm"
    return "hot"
