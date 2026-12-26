def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def convert(value, unit):
    if unit == "C":
        return celsius_to_fahrenheit(value)
    elif unit == "F":
        return fahrenheit_to_celsius(value)
    else:
        return "Invalid unit"

print(convert(100, "C"))
print(convert(212, "F"))