# Kilometer to Miles
def km_to_miles(km):
    return km * 0.621371

# Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

# Miles to Kilometer
def miles_to_km(miles):
    return miles * 1.60934

# Fahrenheit to Celsius
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

# Function calls
print("10 KM to Miles:", km_to_miles(10))
print("25 Celsius to Fahrenheit:", celsius_to_fahrenheit(25))
print("5 Miles to KM:", miles_to_km(5))
print("98 Fahrenheit to Celsius:", fahrenheit_to_celsius(98))