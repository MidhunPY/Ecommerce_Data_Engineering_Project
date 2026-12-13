import csv

customers = [
    ["C001", "Arun", "arun@gmail.com", "Chennai", "Tamil Nadu"],
    ["C002", "Priya", "priya@gmail.com", "Bangalore", "Karnataka"],
    ["C003", "Rahul", "rahul@gmail.com", "Mumbai", "Maharashtra"],
    ["C004", "Sneha", "sneha@gmail.com", "Hyderabad", "Telangana"],
    ["C005", "Vijay", "vijay@gmail.com", "Delhi", "Delhi"]
]

with open(r"C:\Users\Mahesh\OneDrive\Desktop\ecommerce-data-engineering\data\raw\customers.csv","w",newline="") as file:

    writer = csv.writer(file)
    writer.writerow(["customer_id","customer_name","email","city","state"])
    writer.writerows(customers)

print("Customers.csv created successfully")     