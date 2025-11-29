#UNIT CONVERSION
def unit_converter():
    print(" Unit Converter")
    print("1.Kilometer to Miles")
    print("2.Centimeter to Inches")
    print("3.Kilogram to Pounds")
    print("4.Exit")

    choice = int(input("Select an option(1-4): "))
    if choice == 1:
        km =float(input("Enter value in kilometers: "))
        miles =km*0.621371
        print("Miles:", miles)
    elif choice == 2:
        cm =float(input("Enter value in centimeters: "))
        inches =cm/2.54
        print("Inches:",inches)
    elif choice == 3:
        kg =float(input("Enter value in kilograms: "))
        pounds =kg*2.20462
        print("Pounds:", pounds)
    elif choice == 4:
        print("Exiting...")
    else:
        print("Invalid choice! Please select between 1-4.")

unit_converter()
