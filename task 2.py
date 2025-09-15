# Hardcoded stock prices
prices = {"AAPL": 180, "TSLA": 250, "GOOG": 2800, "MSFT": 300}

portfolio = {}  # to store user input
total = 0

# Take input from user
print("use upper case")
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in prices:
        print("❌ Stock not in list. Try again.")
        continue
    qty = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + qty

# Calculate total investment
for stock, qty in portfolio.items():
    total += prices[stock] * qty

print("\n📊 Your Portfolio:")
for stock, qty in portfolio.items():
    print(f"{stock} x {qty} = ${prices[stock] * qty}")
print(f"➡️ Total Investment = ${total}")

# Save to file 
with open("portfolio.txt", "w") as f:
    for stock, qty in portfolio.items():
        f.write(f"{stock},{qty},{prices[stock] * qty}\n")
    f.write(f"Total,{total}\n")

print("\n✅ Portfolio saved to portfolio.txt")
