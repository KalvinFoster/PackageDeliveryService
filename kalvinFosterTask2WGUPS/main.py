# Name: Kalvin Foster
# Student ID: 001298714
# main.py will contain the logic for this program and the display for the user interface in the terminal window.

import csv
from package import Package
from create_hash_map import Create_hash_map
from datetime import time, datetime, timedelta
from truck import Truck

# Function to parse time from string (helper)
def parse_time_string(time_str):
    if time_str.strip() == "" or time_str.strip().upper() == "EOD":
        return None
    try:
        hour, minute = map(int, time_str.strip().replace("AM", "").replace("PM", "").split(":"))
        if "PM" in time_str and hour != 12:
            hour += 12
        elif "AM" in time_str and hour == 12:
            hour = 0
        return time(hour, minute)
    except:
        return None



# Create the Hash Table for packages
hash_table = Create_hash_map(hash_table_size=10)

# Load packages from CSV
with open("WGUPS Package File.csv", mode='r', encoding='utf-8-sig') as file:
    reader = csv.reader(file)
    for row in reader:

        # Unpack each value from the row
        package_id = int(row[0])
        address = row[1]
        city = row[2]
        state = row[3]
        zip_code = row[4]
        deadline = row[5]
        weight = row[6]
        notes = row[7]
        status = row[8] if len(row) > 8 else "At Hub"
        delivery_time = parse_time_string(row[9]) if len(row) > 9 else None

        # Create a Package object
        package = Package(package_id, address, city, state, zip_code,
                          deadline, weight, notes, status, delivery_time)

        # Insert the package into the hash table
        hash_table.insert_package(package)


# Testing Print hash table for packages to verify
#print(hash_table)




# Crate an array to hold my addresses for the packages
address_array = []

# Read in the address csv file and store data in an array
with open("address.csv", mode='r', encoding='utf-8-sig') as file:
    reader = csv.reader(file)
    for row in reader:
        # Unpack each value from the row
        address_array.append(row[0])

# Test if iI can search and print the array of addresses
#print(address_array)


# read in the distance data
distance_array = []

with open("WGUPS Distance Table.csv", mode='r', encoding='utf-8-sig') as file:
    reader = csv.reader(file)
    for row in reader:
        # Unpack each value from the row
        distance_array.append(row)

# Test if distance_array has stored all of its data
#print(distance_array)
#print(distance_array[12])

# Create Truck objects
# and set their start times
# setting truck 3 to start after the other trucks
trucks = [] # empty array to hold my trucks
for i in range(1, 4): # Creating trucks 1, 2, 3
    if i < 3:
        new_truck = Truck(truck_id=i, truck_miles=0, truck_start_time=datetime(year=datetime.now().year, month=datetime.now().month, day=datetime.now().day, hour=8, minute=0), truck_finish_time=datetime(year=datetime.now().year, month=datetime.now().month, day=datetime.now().day, hour=0, minute=0))
    else:
        new_truck = Truck(truck_id=i, truck_miles=0, truck_start_time=datetime(year=datetime.now().year, month=datetime.now().month, day=datetime.now().day, hour=0, minute=0), truck_finish_time=datetime(year=datetime.now().year, month=datetime.now().month, day=datetime.now().day, hour=0, minute=0))
    trucks.append(new_truck)

# Load the trucks with packages
# this is where im pre deciding what packages are going onto each truck for delivery
truck1_package_ids = [13, 14, 15, 16, 19, 20, 26, 27]
truck2_package_ids = [29, 30, 31, 34, 37, 40, 3, 18, 36, 38, 11, 12, 17, 21, 22, 24]
truck3_package_ids = [1, 6, 25, 2, 4, 7, 8, 9, 10, 23,  28, 32, 33, 35, 39]


# Look up package objects using the create hash table class
truck1_packages = [hash_table.lookup(pid) for pid in truck1_package_ids]
truck2_packages = [hash_table.lookup(pid) for pid in truck2_package_ids]
truck3_packages = [hash_table.lookup(pid) for pid in truck3_package_ids]

# for each truck assign the list of packages to it
trucks[0].truck_packages.extend(truck1_packages)
trucks[1].truck_packages.extend(truck2_packages)
trucks[2].truck_packages.extend(truck3_packages)

# attatching which truck is carrying which packages
for pkg in truck1_packages:
    pkg.truck = trucks[0]

for pkg in truck2_packages:
    pkg.truck = trucks[1]

for pkg in truck3_packages:
    pkg.truck = trucks[2]

# Test is trucks are holding packages and test if i can remove them
#for i in range(0, 3):
    #print(trucks[i])
#T1_delivered_packages = trucks[0].truck_packages.pop(1)
print(" ------------- | Start of day truck info | ------------- ")
for i in range(0, 3):
    print(
        "Truck ID: " + str(trucks[i].truck_id) +
        " | Start Time: " + str(trucks[i].truck_start_time) +
        " | Number of Packages on Truck " + str(len(trucks[i].truck_packages)))
print("Truck ID: 3 | Will not start until Truck 1 finishes delivering all of its packages.")
print("")
print(" ------------- | Truck Delivery start message | ------------- ")

# Defining delivery start logic
for truck in trucks:

    if truck.truck_id == trucks[2].truck_id: # this is making sure that my last truck does not start tell after my first truck
        truck.truck_start_time = trucks[0].truck_finish_time
        current_time = truck.truck_start_time
        current_location = address_array[0]  # this is the WGU address HUB spot
        print(f"\n Truck ID: {truck.truck_id} starting delivery at {truck.truck_start_time.strftime('%H:%M')}AM")
    else:
        current_time = truck.truck_start_time
        finished_time = truck.truck_finish_time
        current_location = address_array[0] # this is the WGU address HUB spot
        print(f"\n Truck ID: {truck.truck_id} starting delivery at {truck.truck_start_time.strftime('%H:%M')}AM")

    while truck.truck_packages:
        # Filter packages that have a deadline before EOD (i.e., not 'EOD') into urgent_packages
        urgent_packages = [pkg for pkg in truck.truck_packages if pkg.package_delivery_deadline != 'EOD']

        if urgent_packages:
            # Pick the nearest urgent package first
            closest_package = min(
                urgent_packages,
                key=lambda pkg: float(
                    distance_array[
                        max(address_array.index(current_location), address_array.index(pkg.package_address))][
                        min(address_array.index(current_location), address_array.index(pkg.package_address))
                    ]
                )
            )
        else:
            # Fall back to nearest package (EOD or no deadline) to deliver last
            closest_package = min(
                truck.truck_packages,
                key=lambda pkg: float(
                    distance_array[
                        max(address_array.index(current_location), address_array.index(pkg.package_address))][
                        min(address_array.index(current_location), address_array.index(pkg.package_address))
                    ]
                )
            )


        #destination = closest_package.package_address
        closest_package.status = "En Route:"
        truck.truck_delivered_packages.append(closest_package)
        truck.truck_packages.remove(closest_package)

        try:
            i = address_array.index(current_location)
            j = address_array.index(closest_package.package_address)
            distance = distance_array[max(i, j)][min(i, j)]
        except ValueError:
            #print(f"\n {current_location} not found in {truck.truck_packages}")
            distance = 0

        # Calculate travel time / update delivery time / update gas milage
        travel_time = timedelta(minutes=(float(distance)/18.0) * 60)
        current_time += travel_time


        closest_package.delivery_time = current_time
        truck.truck_miles += float(distance)
        closest_package.status = "Delivered"
        closest_package.truck_number = truck.truck_id


    truck.truck_finish_time = current_time



print("")
print(" ------------- | End of day truck info | ------------- ")
for i in range(0, 3):
    print(
        "Truck ID: " + str(trucks[i].truck_id) +
        " | Finish Time: " + str(trucks[i].truck_finish_time) +
        " | Number of Packages on Truck " + str(len(trucks[i].truck_packages)))

#Test printing time info
#start_time = datetime.now()
#print(start_time.strftime('%H:%M'))

# display user selection options
def show_menu():
    print("\n===== Package Delivery Menu =====")
    print("1. View all packages")
    print("2. Search for a package by ID")
    print("3. Input a time to see package status at that time")
    print("4. Quit")


# The main loop for the program
def main():
    # Main Menue Loop
    while True:
        show_menu()
        user_selection = input("Select an option (1-4):").strip()


# OPTION 1 FOR MAIN MENUE
        if user_selection == '1':
            hash_table.print_all_packages()



#   OPTION 2 FOR MAIN MENUE
        elif user_selection == '2':
            # Test Print lookup request for package hash table
                while True:
                    try:
                        user_input = int(input("Look up a package ID: "))
                        print(hash_table.lookup(user_input))
                        break # Exit while loop if successfull
                    except ValueError:
                        print(("Please enter a valid package ID."))



#   OPTION 3 FOR MAIN MENUE
        elif user_selection == '3':
            user_input = input("Enter a time (e.g., 08:00, 10:30, 14:00): ")
            try:
                input_time = datetime.strptime(user_input, '%H:%M')  # datetime object for comparison
                input_time = input_time.replace( # Need for formatting, was quite the headache, remember this in future
                    year=datetime.now().year,
                    month=datetime.now().month,
                    day=datetime.now().day
                )
            except ValueError:
                print("Invalid time format. Please use HH:MM.")
                exit()

            print(f"\nPackage statuses at {input_time.strftime('%H:%M')}:\n")
            print("Truck ID | Package ID |      Package Address     | Delivery Deadline |   Status   | Delivery Time")

            total_miles_at_time = 0.0 # To sum all total truck miles

            # Loop through packages in the hash table
            for truck in trucks:
                current_location = address_array[0]
                truck_miles_at_time = 0.0

                print(f"\n--- Truck {truck.truck_id} ---")

                for package in truck.truck_delivered_packages:
                    package_id = package.package_id
                    package = hash_table.lookup(package_id)
                    truck_start = package.truck.truck_start_time # Convert truck start and delivery time to datetime for comparison
                    delivery_time = package.delivery_time
                    destination = package.package_address



                    # Logic for statuses,
                    if delivery_time is None or truck_start is None:
                        status = "Delivery time unknown"
                    elif input_time < truck_start:
                        status = f"At Hub, will be delivered at {delivery_time.strftime('%H:%M')}"
                    elif input_time >= delivery_time:
                        status = f"Delivered at {delivery_time.strftime('%H:%M')}"
                    else:
                        status = f"Currently En Route, Delivery time is {delivery_time.strftime('%H:%M')}"

                    # Setting status of packages that are delayed until 9:05am
                    delay_time = datetime.now().replace(hour=9, minute=5, second=0, microsecond=0)
                    if package_id == 6 and input_time < delay_time:
                        status = f"DELAYED on flight---will not arrive to depot until 9:05am"
                    elif package_id == 25 and input_time < delay_time:
                        status = f"DELAYED on flight---will not arrive to depot until 9:05am"
                    elif package_id == 28 and input_time < delay_time:
                        status = f"DELAYED on flight---will not arrive to depot until 9:05am"
                    elif package_id == 32 and input_time < delay_time:
                        status = f"DELAYED on flight---will not arrive to depot until 9:05am"

                    delay_time2 = datetime.now().replace(hour=10, minute=20, second=0, microsecond=0)
                    if package_id == 9 and input_time < delay_time2:
                        package.package_address = "--ERROR--WRONG--ADDRESS--"
                    elif package_id == 9 and input_time > delay_time2:
                        package.package_address = "410 S State St"



                    # Calculate distance for deliveries before input_time
                    if delivery_time is not None and delivery_time <= input_time:
                        try:
                            i = address_array.index(current_location)
                            j = address_array.index(destination)
                            distance = float(distance_array[max(i, j)][min(i, j)])
                        except ValueError as e:
                            print(f"[ERROR] Address not found in address_array: {e}")
                            print(f"current_location: {current_location}, destination: {destination}")
                            distance = 0.0

                        truck_miles_at_time += distance
                        current_location = destination

                    # display the current truck and package info
                    print(f"Truck ID: {truck.truck_id} | Package ID: {package.package_id:2}| Package Address: {package.package_address} | Delivery Deadline: {package.package_delivery_deadline} | {status}  | Running Total Miles: {truck_miles_at_time:.2f}")
                # Print out info on the current truck and its current total miles
                print(f"\nTruck {truck.truck_id} | Total miles driven by {input_time.strftime('%H:%M')}: {truck_miles_at_time:.2f} miles")
                total_miles_at_time += truck_miles_at_time # Total miles accumulated per truck then add to final
            # print out info on truck and all miles sum between all 3
            print(f"\nTotal miles driven by all trucks at {input_time.strftime('%H:%M')}: {total_miles_at_time:.2f} miles")



# OPTION 4 FOR MAIN MENUE
        elif user_selection == '4':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice, Please select a valid option.")







# To run the program
if __name__ == "__main__":
    main()


