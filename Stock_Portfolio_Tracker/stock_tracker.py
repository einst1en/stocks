"""
Stock Portfolio Tracker
=======================
A terminal-based Python application that calculates the total value of stock investments,
displays a formatted summary table, and exports portfolio reports to TXT and CSV formats.

Developed for the CodeAlpha Python Internship.
Author: CodeAlpha Intern
License: MIT
"""

import csv
import os
from datetime import datetime
from typing import Dict, List, Tuple, Union

# Hardcoded dictionary containing available stocks and their current market prices (in USD)
STOCK_PRICES: Dict[str, float] = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 170,
    "NVDA": 950,
    "META": 500,
}


def display_available_stocks() -> None:
    """
    Displays the list of available stocks and their hardcoded market prices
    in a clean, formatted layout.
    """
    print("\n" + "=" * 45)
    print("           AVAILABLE STOCKS & PRICES          ")
    print("=" * 45)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<8} : ${price:>6.2f}")
    print("=" * 45 + "\n")


def get_stock_input() -> List[Dict[str, Union[str, float, int]]]:
    """
    Prompts the user for the number of stocks owned, then interactively collects
    and validates stock symbols and quantities.

    Returns:
        List[Dict[str, Union[str, float, int]]]: A list of dictionaries containing
        validated stock symbol, price, and quantity.
    """
    user_stocks: List[Dict[str, Union[str, float, int]]] = []
    selected_symbols = set()

    # Step 1: Get valid total number of different stocks
    while True:
        try:
            num_input = input("How many different stocks do you own? ").strip()
            if not num_input:
                print("Error: Input cannot be empty. Please enter a valid positive integer.\n")
                continue

            # Check if input is a float/decimal
            if "." in num_input:
                print("Error: Decimal numbers are not allowed. Please enter a whole positive integer.\n")
                continue

            num_stocks = int(num_input)
            if num_stocks <= 0:
                print("Error: Please enter a number greater than 0.\n")
                continue
            break
        except ValueError:
            print("Error: Invalid input! Please enter a whole integer number.\n")

    # Step 2: Loop to get each stock symbol and quantity
    print(f"\nPlease enter details for your {num_stocks} stock(s):\n")
    current_count = 1
    while current_count <= num_stocks:
        symbol = input(f"Enter Stock {current_count} symbol (e.g., AAPL): ").strip().upper()

        # Input Validation: Empty check
        if not symbol:
            print("Error: Stock symbol cannot be empty. Please try again.\n")
            continue

        # Input Validation: Stock existence check
        if symbol not in STOCK_PRICES:
            print(f"Error: '{symbol}' is not in the available stocks list. Please select from the displayed stocks.\n")
            continue

        # Check for duplicates
        if symbol in selected_symbols:
            print(f"Warning: You have already added '{symbol}'. Please enter a different stock.\n")
            continue

        # Get and validate quantity
        while True:
            qty_str = input(f"Enter quantity for {symbol}: ").strip()

            if not qty_str:
                print("Error: Quantity cannot be empty. Please enter a valid integer.\n")
                continue

            if "." in qty_str:
                print("Error: Decimal quantity is not allowed. Enter a whole positive integer.\n")
                continue

            try:
                quantity = int(qty_str)
                if quantity <= 0:
                    print("Error: Quantity must be a positive number greater than zero.\n")
                    continue
                break
            except ValueError:
                print("Error: Invalid quantity! Please enter numbers only (alphabets or special chars are rejected).\n")

        # Save validated stock info
        price = STOCK_PRICES[symbol]
        user_stocks.append({
            "symbol": symbol,
            "price": price,
            "quantity": quantity
        })
        selected_symbols.add(symbol)
        print(f"-> Successfully added {quantity} share(s) of {symbol} @ ${price}/share.\n")
        current_count += 1

    return user_stocks


def calculate_portfolio(
    user_stocks: List[Dict[str, Union[str, float, int]]]
) -> Tuple[List[Dict[str, Union[str, float, int]]], float]:
    """
    Calculates individual stock investment values and total portfolio grand value.

    Args:
        user_stocks (List[Dict]): List of stock dictionaries with symbol, price, quantity.

    Returns:
        Tuple[List[Dict], float]: Detailed portfolio data with calculated line-item total values,
        and the overall grand total portfolio value.
    """
    portfolio_data = []
    grand_total = 0.0

    for item in user_stocks:
        symbol = str(item["symbol"])
        price = float(item["price"])
        quantity = int(item["quantity"])
        investment_value = price * quantity
        grand_total += investment_value

        portfolio_data.append({
            "symbol": symbol,
            "price": price,
            "quantity": quantity,
            "value": investment_value
        })

    return portfolio_data, grand_total


def display_summary(
    portfolio_data: List[Dict[str, Union[str, float, int]]],
    grand_total: float
) -> None:
    """
    Displays a formatted ASCII summary table of the stock portfolio.

    Args:
        portfolio_data (List[Dict]): Calculated portfolio line items.
        grand_total (float): Total value of the stock portfolio.
    """
    print("\n" + "-" * 52)
    print(f"{'Stock':<10} {'Price':<12} {'Quantity':<12} {'Total Value':<14}")
    print("-" * 52)

    for item in portfolio_data:
        print(
            f"{item['symbol']:<10} "
            f"{int(item['price']) if item['price'].is_integer() else item['price']:<12} "
            f"{item['quantity']:<12} "
            f"{int(item['value']) if isinstance(item['value'], (int, float)) and float(item['value']).is_integer() else item['value']:<14}"
        )

    print("-" * 52)
    print(f"Total Portfolio Value = ${int(grand_total) if grand_total.is_integer() else grand_total}")
    print("-" * 52 + "\n")


def save_txt(
    portfolio_data: List[Dict[str, Union[str, float, int]]],
    grand_total: float,
    filepath: str
) -> None:
    """
    Saves the portfolio report into a formatted plain text file.

    Args:
        portfolio_data (List[Dict]): Calculated portfolio line items.
        grand_total (float): Total portfolio value.
        filepath (str): Target output file path.
    """
    output_dir = os.path.dirname(filepath)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filepath, mode="w", encoding="utf-8") as file:
        file.write("=====================================================\n")
        file.write("             STOCK PORTFOLIO SUMMARY REPORT          \n")
        file.write("=====================================================\n")
        file.write(f"Date and Time: {timestamp}\n")
        file.write("-----------------------------------------------------\n")
        file.write(f"{'Stock':<10} {'Price ($)':<12} {'Quantity':<10} {'Investment Value ($)':<20}\n")
        file.write("-----------------------------------------------------\n")

        for item in portfolio_data:
            file.write(
                f"{item['symbol']:<10} "
                f"{item['price']:<12.2f} "
                f"{item['quantity']:<10} "
                f"{item['value']:<20.2f}\n"
            )

        file.write("-----------------------------------------------------\n")
        file.write(f"Grand Total Portfolio Value: ${grand_total:,.2f}\n")
        file.write("=====================================================\n")


def save_csv(
    portfolio_data: List[Dict[str, Union[str, float, int]]],
    grand_total: float,
    filepath: str
) -> None:
    """
    Exports the portfolio report into a CSV file format.

    Args:
        portfolio_data (List[Dict]): Calculated portfolio line items.
        grand_total (float): Total portfolio value.
        filepath (str): Target output file path.
    """
    output_dir = os.path.dirname(filepath)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Metadata Header
        writer.writerow(["Report Title", "Stock Portfolio Summary"])
        writer.writerow(["Date and Time", timestamp])
        writer.writerow([])  # Spacer row

        # Data Header
        writer.writerow(["Stock Symbol", "Price ($)", "Quantity", "Investment Value ($)"])

        # Data Rows
        for item in portfolio_data:
            writer.writerow([
                item["symbol"],
                f"{item['price']:.2f}",
                item["quantity"],
                f"{item['value']:.2f}"
            ])

        # Summary Row
        writer.writerow([])
        writer.writerow(["Grand Total", "", "", f"{grand_total:.2f}"])


def main() -> None:
    """
    Main controller function that manages execution flow of the application.
    """
    print("\n=======================================================")
    print("    WELCOME TO THE CODEALPHA STOCK PORTFOLIO TRACKER    ")
    print("=======================================================")

    # 1. Display available stocks
    display_available_stocks()

    # 2. Get user input with thorough validation
    user_stocks = get_stock_input()

    # 3. Calculate values
    portfolio_data, grand_total = calculate_portfolio(user_stocks)

    # 4. Display summary table in terminal
    display_summary(portfolio_data, grand_total)

    # 5. Ask user if they want to save report
    while True:
        save_choice = input("Save report? (Y/N): ").strip().upper()
        if save_choice in ["Y", "YES"]:
            txt_path = os.path.join("output", "portfolio_summary.txt")
            csv_path = os.path.join("output", "portfolio_summary.csv")

            save_txt(portfolio_data, grand_total, txt_path)
            save_csv(portfolio_data, grand_total, csv_path)

            print("\nReport saved successfully.")
            break
        elif save_choice in ["N", "NO"]:
            print("\nReport saving skipped.")
            break
        else:
            print("Error: Invalid choice! Please enter 'Y' for Yes or 'N' for No.")

    print("\nThank you for using Stock Portfolio Tracker. Goodbye!\n")


if __name__ == "__main__":
    main()
