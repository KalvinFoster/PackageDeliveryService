# create_hash_map.py will take in the data from a csv file and create a hash map.

# define the Hash table Class
# initialize the hashtable
# can adjust based on expected package volume, but for testing im going to use 10
class Create_hash_map:
    def __init__(self, hash_table_size):
        self.hash_table_size = hash_table_size
        self.hash_table = [[] for i in range(hash_table_size)]


    # Hash Table Function taking package_id as input
    def hash_function(self, package_id):
        return package_id % self.hash_table_size

    # Inserting into my Hash Table
    def insert_package(self, package):
        index = self.hash_function(package.package_id)
        self.hash_table[index].append(package)

    # Function for looking up packages
    def lookup(self, package_id):
        index = self.hash_function(package_id)
        for package in self.hash_table[index]:
            if package.package_id == package_id:
                return package
        return None # if no id exists

    def print_all_packages(self):
        all_packages = []

        # Collect all packages from all buckets
        for bucket in self.hash_table:
            for package in bucket:
                all_packages.append(package)

        # Sort all packages by package_id
        all_packages.sort(key=lambda p: p.package_id)

        # Print each package on its own line for main menue
        for package in all_packages:
            print(f"{package.package_id} | {package}")

    #Useful for printing my Package Object in a more easily readable format.
    def __str__(self):
        output = []
        for i, bucket in enumerate(self.hash_table):
            bucket_str = ", ".join(str(pkg) for pkg in bucket)
            output.append(f"Bucket {i}: [{bucket_str}]")
        return "\n".join(output)

    # Useful for debugging my Package Object in a more easily readable format.
    def __repr__(self):
        output = []
        for i, bucket in enumerate(self.hash_table):
            bucket_str = ", ".join(str(pkg) for pkg in bucket)
            output.append(f"Bucket {i}: [{bucket_str}]")
        return "\n".join(output)