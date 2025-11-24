print("Welcome to my Sales Tracker Program!")
sales = input("How many sales did you make today? ")

try:
    sales = float(sales)
except ValueError:
    print("Please enter a valid number for sales.")
    exit()
weekly_sales = sales * 7
print(f"You recorded {sales} sales today.")
print(f"You're on track to do {weekly_sales} in sales this week.")