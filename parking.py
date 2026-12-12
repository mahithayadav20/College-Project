
# PARKING LIMIT ALERT SYSTEM
# Group: S17 - Limit Alert

# Module III: Class and Object
class ParkingSystem:

    def __init__(self, limit):
        self.limit = limit
        self.parked_vehicles = []

    # Module II: Function
    def park_vehicle(self):
        vehicle = input("Enter Vehicle Number: ")

        # Module I: If-else condition
        if vehicle in self.parked_vehicles:
            print("Vehicle already parked!")

        elif len(self.parked_vehicles) < self.limit:

            self.parked_vehicles.append(vehicle)

            # Module III: File Handling
            with open("parking.txt", "a") as file:
                file.write(vehicle + "\n")

            print("Vehicle Parked Successfully!")

            available = self.limit - len(self.parked_vehicles)

            if available == 0:
                print("ALERT: PARKING IS FULL!")
            elif available <= 2:
                print("WARNING: Only", available,
                      "parking spaces left!")
            else:
                print("Available Spaces:", available)

        else:
            print("SORRY! PARKING IS FULL!")
            print("Limit Alert Activated!")

    # Remove vehicle
    def remove_vehicle(self):
        vehicle = input("Enter Vehicle Number to Remove: ")

        if vehicle in self.parked_vehicles:
            self.parked_vehicles.remove(vehicle)
            print("Vehicle Removed Successfully!")
        else:
            print("Vehicle Not Found!")

    # Display parking details
    def display_status(self):

        print("\n----- PARKING STATUS -----")
        print("Total Parking Limit:", self.limit)
        print("Parked Vehicles:", len(self.parked_vehicles))
        print("Available Spaces:",
              self.limit - len(self.parked_vehicles))

        print("Vehicle List:", self.parked_vehicles)

        if len(self.parked_vehicles) == self.limit:
            print("ALERT: PARKING FULL!")
        else:
            print("Parking Available")

# Module IV: Exception Handling
try:

    limit = int(input("Enter Total Parking Limit: "))

    if limit <= 0:
        raise ValueError("Parking limit must be greater than zero")

    # Create object
    parking = ParkingSystem(limit)

    # Module I: While Loop
    while True:

        print("\n===== PARKING LIMIT ALERT SYSTEM =====")
        print("1. Park Vehicle")
        print("2. Remove Vehicle")
        print("3. View Parking Status")
        print("4. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            parking.park_vehicle()

        elif choice == "2":
            parking.remove_vehicle()

        elif choice == "3":
            parking.display_status()

        elif choice == "4":
            print("Thank You! Program Closed.")
            break

        else:
            print("Invalid Choice! Try Again.")

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Something went wrong:", e)
