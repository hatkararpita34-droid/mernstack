"""
CodeAlpha Python Internship - Task 2: Stock Portfolio Tracker
Calculates total investment value based on hardcoded stock prices.

Concepts used: dictionary, input/output, basic arithmetic, file handling.
"""

import os
from datetime import datetime

# Hardcoded stock prices (in USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 175,
    "MSFT": 420,
    "META": 480,
    "NFLX": 650,
    "NVDA": 120,
}


def display_available_stocks():
    print("\nAvailable stocks and prices (per share):")
    print("-" * 35)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<8} ${price}")
    print("-" * 35)


def get_portfolio_from_user():
    """Collect stock symbols and quantities from the user."""
    portfolio = {}
    print("\nEnter stock symbol and quantity (type 'done' as symbol to finish).")

    while True:
        symbol = input("\nStock symbol: ").upper().strip()
        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' is not in our price list. Please choose from the available stocks.")
            continue

        try:
            quantity = int(input(f"Quantity of {symbol}: ").strip())
            if quantity <= 0:
                print("Quantity must be a positive number.")
                continue
        except ValueError:
            print("Please enter a valid whole number for quantity.")
            continue

        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.")

    return portfolio


def calculate_investment(portfolio):
    """Calculate value per stock and total investment."""
    breakdown = {}
    total = 0
    for symbol, quantity in portfolio.items():
        value = STOCK_PRICES[symbol] * quantity
        breakdown[symbol] = value
        total += value
    return breakdown, total


def display_summary(portfolio, breakdown, total):
    print("\n" + "=" * 40)
    print("        PORTFOLIO SUMMARY")
    print("=" * 40)
    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = breakdown[symbol]
        print(f"{symbol:<8} {quantity:>4} x ${price:<6} = ${value:,.2f}")
    print("-" * 40)
    print(f"{'TOTAL INVESTMENT:':<25} ${total:,.2f}")
    print("=" * 40)


def save_to_file(portfolio, breakdown, total, filename="portfolio_summary.txt"):
    with open(filename, "w") as f:
        f.write("CodeAlpha Stock Portfolio Tracker\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 40 + "\n")
        for symbol, quantity in portfolio.items():
            price = STOCK_PRICES[symbol]
            value = breakdown[symbol]
            f.write(f"{symbol:<8} {quantity:>4} x ${price:<6} = ${value:,.2f}\n")
        f.write("-" * 40 + "\n")
        f.write(f"TOTAL INVESTMENT: ${total:,.2f}\n")
    print(f"\nSummary saved to '{os.path.abspath(filename)}'")


def main():
    print("=" * 40)
    print("     STOCK PORTFOLIO TRACKER")
    print("=" * 40)

    display_available_stocks()
    portfolio = get_portfolio_from_user()

    if not portfolio:
        print("\nNo stocks were added. Exiting.")
        return

    breakdown, total = calculate_investment(portfolio)
    display_summary(portfolio, breakdown, total)

    save_choice = input("\nSave this summary to a file? (y/n): ").lower().strip()
    if save_choice == "y":
        save_to_file(portfolio, breakdown, total)


if __name__ == "__main__":
    main()
