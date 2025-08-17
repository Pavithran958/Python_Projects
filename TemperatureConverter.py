# Temperature Converter
# Developed by Pavithran

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def main():
    print("===== Temperature Converter =====")
    choice = input("Convert (C)elsius to Fahrenheit or (F)ahrenheit to Celsius? ").upper()

    if choice == "C":
        c = float(input("Enter temperature in Celsius: "))
        print(f"{c} °C = {celsius_to_fahrenheit(c):.2f} °F")
    elif choice == "F":
        f = float(input("Enter temperature in Fahrenheit: "))
        print(f"{f} °F = {fahrenheit_to_celsius(f):.2f} °C")
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
