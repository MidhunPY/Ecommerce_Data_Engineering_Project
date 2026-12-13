import csv

products = [
    ["P001", "Wireless Mouse", "Electronics", 800, 500],
    ["P002", "Mechanical Keyboard", "Electronics", 2500, 1700],
    ["P003", "USB-C Cable", "Accessories", 600, 300],
    ["P004", "Office Chair", "Furniture", 7000, 5000],
    ["P005", "Water Bottle", "Home & Kitchen", 900, 500],
    ["P006", "Running Shoes", "Fashion", 3500, 2200],
    ["P007", "Backpack", "Fashion", 1800, 1000],
    ["P008", "Bluetooth Speaker", "Electronics", 2200, 1400],
    ["P009", "Notebook", "Stationery", 200, 100],
    ["P010", "Desk Lamp", "Home & Kitchen", 1200, 700]
]

with open(r"C:\Users\Mahesh\OneDrive\Desktop\ecommerce-data-engineering\data\raw\products.csv","w",newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["product_id", "product_name", "category", "price", "cost"])
    writer.writerows(products)

print("Products.csv uploaded successfully")    

