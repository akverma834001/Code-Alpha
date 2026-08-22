# Task 2: Stock Portfolio Tracker
# Save this file as: stock_tracker.py

STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 140.0,
    "MSFT": 330.0,
    "AMZN": 130.0
}

def stock_portfolio_tracker():
    portfolio = {}
    
    print("=" * 40)
    print("       STOCK PORTFOLIO TRACKER        ")
    print("=" * 40)
    print("\nAvailable Stocks & Prices:")
    for ticker, price in STOCK_PRICES.items():
        print(f"  * {ticker:<6} : ${price:.2f}")
    
    print("\nInstructions: Enter ticker symbol and quantity.")
    print("Type 'done' when you finish adding stocks.\n")

    # Input collection loop
    while True:
        ticker = input("Enter stock ticker symbol (or 'done'): ").strip().upper()
        
        if ticker == "DONE":
            break
            
        if not ticker:
            continue

        if ticker not in STOCK_PRICES:
            print(f"[!] '{ticker}' not found. Please choose from: {', '.join(STOCK_PRICES.keys())}\n")
            continue

        while True:
            qty_input = input(f"Enter quantity of {ticker}: ").strip()
            try:
                quantity = int(qty_input)
                if quantity <= 0:
                    print("Quantity must be a positive integer. Try again.")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        portfolio[ticker] = portfolio.get(ticker, 0) + quantity
        print(f"[✓] Added {quantity} share(s) of {ticker}.\n")

    if not portfolio:
        print("\nNo stocks entered. Exiting program.")
        return

    # Portfolio computation
    total_portfolio_value = 0.0
    summary_lines = []

    print("\n" + "=" * 40)
    print("          PORTFOLIO SUMMARY           ")
    print("=" * 40)

    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        item_total = price * qty
        total_portfolio_value += item_total
        line = f"{ticker:<6} | {qty:>3} shares @ ${price:>6.2f} = ${item_total:>9.2f}"
        print(line)
        summary_lines.append(line)

    total_line = f"\nTotal Investment Value: ${total_portfolio_value:,.2f}"
    print("-" * 40)
    print(f"Total Investment Value: ${total_portfolio_value:,.2f}")
    print("=" * 40)

    # Optional file export
    save_option = input("\nSave results to file? (txt / csv / n): ").strip().lower()
    
    if save_option == "txt":
        with open("portfolio_summary.txt", "w", encoding="utf-8") as file:
            file.write("--- STOCK PORTFOLIO SUMMARY ---\n\n")
            for line in summary_lines:
                file.write(line + "\n")
            file.write(total_line + "\n")
        print("[✓] Report successfully saved to 'portfolio_summary.txt'.")

    elif save_option == "csv":
        with open("portfolio_summary.csv", "w", encoding="utf-8") as file:
            file.write("Stock,Quantity,Price Per Share,Total Value\n")
            for ticker, qty in portfolio.items():
                price = STOCK_PRICES[ticker]
                file.write(f"{ticker},{qty},{price:.2f},{(price * qty):.2f}\n")
            file.write(f"TOTAL,,, {total_portfolio_value:.2f}\n")
        print("[✓] Report successfully saved to 'portfolio_summary.csv'.")
    else:
        print("Report not saved to file.")

if __name__ == "__main__":
    stock_portfolio_tracker()