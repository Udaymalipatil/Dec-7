import re

total_slots = 50
parking = []

while True:
    print("\n--- SMART PARKING SYSTEM ---")
    print("1. Vehicle Entry")
    print("2. Vehicle Exit")
    print("3. Display Available Slots")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        if len(parking) < total_slots:

            vehicle = input("Enter vehicle number: ").upper()

            # Validate Indian vehicle number
            pattern = r"^[A-Z]{2}[0-9]{2}[A-Z]{1,3}[0-9]{4}$"

            if re.match(pattern, vehicle):

                if vehicle not in parking:
                    parking.append(vehicle)

                    print("Vehicle number is valid!")
                    print("Vehicle parked successfully!")
                    print("Allocated Slot:", len(parking))

                else:
                    print("Vehicle is already parked!")

            else:
                print("Invalid Indian vehicle number!")

        else:
            print("Parking is FULL!")

    elif choice == 2:
        vehicle = input("Enter vehicle number to exit: ").upper()

        if vehicle in parking:
            parking.remove(vehicle)
            print("Vehicle exited successfully!")
            print("Parking slot released.")

        else:
            print("Vehicle not found!")

    elif choice == 3:
        available = total_slots - len(parking)

        print("Total Slots:", total_slots)
        print("Occupied Slots:", len(parking))
        print("Available Slots:", available)

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")