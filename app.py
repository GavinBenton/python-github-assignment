#Welcome message
print("Welcome to my Sales Tracker Program!")

# Ask user for daily sales input
sales = input("How many sales did you make today? ")

# Convert input to a number with error handling
try:
    sales = float(sales)
except ValueError:
    print("Please enter a valid number for sales.")
    exit()

#Calculates weekly sales
weekly_sales = sales * 7

#Display results in clear format
print(f"You recorded {sales} sales today.")
print(f"You're on track to do {weekly_sales} in sales this week.")