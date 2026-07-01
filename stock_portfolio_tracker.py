# Fixed prices for available stocks
prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400
}

portfolio = {}

print("--- STOCK PORTFOLIO TRACKER ---")
print("Available Stocks in system: AAPL, TSLA, MSFT")

# Get portfolio data from user
while True:
    name = input("\nEnter stock symbol (or type 'stop' to finish): ")
    if name == "stop":
        break
        
    if name in prices:
        qty = int(input("Enter number of shares you own: "))
        portfolio[name] = qty
    else:
        print("Stock not found in our system list!")

# Calculate totals and save data
total_value = 0
file = open("portfolio_report.txt", "w")

print("\n--- YOUR INVESTMENT REPORT ---")
file.write("--- YOUR INVESTMENT REPORT ---\n")

for stock in portfolio:
    share_price = prices[stock]
    share_qty = portfolio[stock]
    cost = share_qty * share_price
    total_value = total_value + cost
    
    line = stock + ": " + str(share_qty) + " shares = $" + str(cost)
    print(line)
    file.write(line + "\n")

print("Total Portfolio Value: $" + str(total_value))
file.write("Total Portfolio Value: $" + str(total_value) + "\n")

file.close()
print("\nReport successfully saved inside 'portfolio_report.txt'")
