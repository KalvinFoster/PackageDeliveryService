# package.py is my package class that will create package objects
from datetime import time


#defining the package class
class Package:
    def __init__(self, package_id, package_address, package_city, package_state, package_zip, package_delivery_deadline, package_weight_in_kilo, package_notes, status, delivery_time):
        self.package_id = package_id
        self.package_address = package_address
        self.package_city = package_city
        self.package_state = package_state
        self.package_zip = package_zip
        self.package_delivery_deadline = package_delivery_deadline
        self.package_weight_in_kilo = package_weight_in_kilo
        self.package_notes = package_notes
        self.status = status
        self.delivery_time = delivery_time
        self.truck_number = None



    #Useful for printing my Package Object in a more easily readable format.
    def __str__(self):
        return (f"ID:{self.package_id} | Address:{self.package_address} | City:{self.package_city} |"
                f" State:{self.package_state} | Zip:{self.package_zip} | Delivery Deadline:{self.package_delivery_deadline} |"
                f" Weight:{self.package_weight_in_kilo} | Notes:{self.package_notes} |"
                f" Package Status:{self.status} | Delivery Time:{self.delivery_time} | Truck Number:{self.truck_number}")

    # Useful for debugging my Package Object in a more easily readable format.
    def __repr__(self):
        return (f"ID:{self.package_id} | Address:{self.package_address} | City:{self.package_city} |"
                f" State:{self.package_state} | Zip:{self.package_zip} | Delivery Deadline:{self.package_delivery_deadline} |"
                f" Weight:{self.package_weight_in_kilo} | Notes:{self.package_notes} |"
                f" Package Status:{self.status} | Delivery Time:{self.delivery_time} | Truck Number:{self.truck_number}")


# Test if prints to terminal
# p1 = Package( 1, 50, "Walla Walla", "WA", 99362, 10, 20, "Shit", "9am", "10pm")
#print(p1)
