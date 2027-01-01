
def km_to_miles(km):
    return km * 0.621371

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def miles_to_km(miles):
    return miles * 1.60934

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


print("===== UNIT CONVERTER =====")
print("1. Kilometer to Miles")
print("2. Celsius to Fahrenheit")
print("3. Miles to Kilometer")
print("4. Fahrenheit to Celsius")

try:
    choice = int(input("Enter your choice (1-4): "))

    if choice not in [1, 2, 3, 4]:
        print("Error: Invalid menu option!")

    else:
        number_input = input("Enter the value: ").strip()

        if number_input == "":
            print("Error: Value cannot be empty!")

        else:
            number = float(number_input)

            if choice == 1:
                result = km_to_miles(number)
                print(f"Result: {result:.2f} miles")

            elif choice == 2:
                result = celsius_to_fahrenheit(number)
                print(f"Result: {result:.2f} Fahrenheit")

            elif choice == 3:
                result = miles_to_km(number)
                print(f"Result: {result:.2f} km")

            elif choice == 4:
                result = fahrenheit_to_celsius(number)
                print(f"Result: {result:.2f} Celsius")

except ValueError:
    print("Error: Please enter a valid number!")

except Exception as e:
    print("Something went wrong:", e)
