def stock_portfolio_tracker():
    # Hardcoded dictionary of stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "AMZN": 175,
        "MSFT": 420
    }

    print("--- Welcome to Stock Portfolio Tracker ---")
    print("Available Stocks and Prices per share:")
    for stock, price in stock_prices.items():
        print(f"  {stock}: ${price}")
    print("-" * 40)

    portfolio = {}

    # User input loop
    while True:
        symbol = input("Enter stock symbol to buy (or type 'done' to finish): ").upper().strip()
        
        if symbol == 'DONE':
            break
            
        if symbol not in stock_prices:
            print("Invalid stock symbol. Please choose from the available list.")
            continue
            
        try:
            quantity = int(input(f"Enter quantity for {symbol}: "))
            if quantity < 0:
                print("Quantity cannot be negative. Try again.")
                continue
        except ValueError:
            print("Please enter a valid number for quantity.")
            continue
            
        # Add or update stock quantity in portfolio
        if symbol in portfolio:
            portfolio[symbol] += quantity
        else:
            portfolio[symbol] = quantity
            
        print(f"Added {quantity} shares of {symbol} to your portfolio.\n")

    if not portfolio:
        print("No stocks added to the portfolio. Exiting program.")
        return

    # Calculate total investment
    print("\n" + "="*30)
    print("YOUR PORTFOLIO SUMMARY")
    print("="*30)
    
    total_investment = 0
    summary_lines = ["--- Stock Portfolio Summary ---\n"]
    
    for symbol, quantity in portfolio.items():
        price = stock_prices[symbol]
        holding_value = price * quantity
        total_investment += holding_value
        
        line = f"Stock: {symbol} | Qty: {quantity} | Price: ${price} | Value: ${holding_value}"
        print(line)
        summary_lines.append(line + "\n")
        
    total_line = f"\nTotal Portfolio Investment Value: ${total_investment}"
    print("="*30)
    print(total_line)
    summary_lines.append(total_line)

    # Optional file saving
    save_choice = input("\nDo you want to save this portfolio summary to a text file? (yes/no): ").lower().strip()
    if save_choice in ['y', 'yes']:
        filename = "portfolio_summary.txt"
        with open(filename, "w") as file:
            file.writelines(summary_lines)
        print(f"Portfolio successfully saved to {filename}!")

if __name__ == "__main__":
    stock_portfolio_tracker()
    