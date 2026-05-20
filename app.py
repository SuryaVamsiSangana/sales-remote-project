import csv

sales = []

# Read CSV file
with open("sales.csv", "r") as file:
    csv_reader = csv.DictReader(file)

    for row in csv_reader:
        sales.append(int(row["sales"]))

# Calculations
total_sales = sum(sales)
average_sales = total_sales / len(sales)
highest_sale = max(sales)

# Print report
print("Sales Report")
print("----------------")

print(f"Total Sales: {total_sales}")
print(f"Average Sales: {average_sales}")
print(f"Highest Sale: {highest_sale}")