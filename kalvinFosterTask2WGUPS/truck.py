# truck.py is my truck class that will create the three truck objects needed.

# Defining the Truck class
class Truck:
    def __init__(self, truck_id, truck_miles, truck_start_time, truck_finish_time):
        self.truck_id = truck_id
        self.truck_miles = truck_miles
        self.truck_start_time = truck_start_time
        self.truck_finish_time = truck_finish_time
        self.truck_packages = []
        self.truck_delivered_packages = []

    def __str__(self):
        return f"Truck number: {self.truck_id} | Current Departure Time: {self.truck_start_time} | Current Number of Packages: {len(self.truck_packages)} | Miles used: {self.truck_miles} | Finish Time: {self.truck_finish_time}"



#print(truck1.truck_number)
#print(truck1.truck_miles)
#print(truck1.truck_packages)