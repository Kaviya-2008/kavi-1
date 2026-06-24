 # Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 200,
    "AMZN": 170
}

# User input
stock_name = input("Enter Stock Name: ").upper()
quantity = int(input("Enter Quantity: "))

# Check stock and calculate investment
if stock_name in stock_prices:
    total_value = stock_prices[stock_name] * quantity

    print("\nStock Name:", stock_name)
    print("Price per Share:", stock_prices[stock_name])
    print("Quantity:", quantity)
    print("Total Investment Value:", total_value)

else:
    print("❌ Stock not found!")