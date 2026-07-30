# Stock Portfolio Tracker

A terminal-based Python application developed for the **CodeAlpha Python Internship**. The application enables users to calculate the total market value of their stock investments, view formatted itemized summaries in the terminal, and export reports into plain text (`.txt`) and comma-separated values (`.csv`) formats.

---

## Project Overview

The **Stock Portfolio Tracker** is designed as a lightweight, user-friendly tool to track personal stock holdings against predefined market prices. The application features extensive input validation to ensure seamless terminal interaction, preventing crashes from common user input errors like non-numeric entries, decimal quantities, negative numbers, or invalid ticker symbols.

---

## Features

- 📈 **Predefined Ticker Display**: Displays available stock ticker symbols alongside current market prices upon launch.
- 🛡️ **Robust Input Validation**:
  - Validates stock symbols against the supported dictionary (case-insensitive & whitespace trimmed).
  - Enforces positive integer quantities (rejects floats/decimals, negative numbers, and non-numeric characters).
  - Prevents duplicate entry of the same stock symbol in a single session.
  - Gracefully handles empty inputs and prompts until valid input is received.
- 📊 **Formatted Terminal Output**: Renders a clean ASCII summary table containing individual stock prices, quantities, calculated values, and grand total portfolio value.
- 💾 **Multi-Format Report Export**: Option to save reports simultaneously into `output/portfolio_summary.txt` and `output/portfolio_summary.csv` complete with execution timestamps.
- 🔒 **Zero External Dependencies**: Built 100% using Python's standard library for maximum portability and offline execution.

---

## Folder Structure

```text
Stock_Portfolio_Tracker/
│── stock_tracker.py
│── README.md
│── requirements.txt
│── .gitignore
├── output/
│   ├── portfolio_summary.txt
│   └── portfolio_summary.csv
└── screenshots/
    ├── program_execution.png
    └── output_file.png
```

---

## Technologies Used

- **Language**: Python 3.8+
- **Standard Library Modules**:
  - `csv`: Writing structured comma-separated output files.
  - `datetime`: Generating accurate date and time stamps for report outputs.
  - `os`: File system path operations and automatic directory creation.
  - `typing`: Type hinting for enhanced code clarity and maintenance (`Dict`, `List`, `Tuple`, `Union`).

---

## Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/Stock_Portfolio_Tracker.git
   cd Stock_Portfolio_Tracker
   ```

2. **Verify Python Installation**:
   Ensure Python 3.8 or higher is installed on your system:
   ```bash
   python --version
   ```

3. **Dependencies**:
   No external packages are required. You can inspect `requirements.txt` to verify.

---

## How to Run

Execute the script directly from your terminal or command prompt:

```bash
python stock_tracker.py
```

### Steps during execution:
1. Review the displayed available stock tickers and prices.
2. Enter the total number of distinct stocks you own.
3. Enter the symbol (e.g., `AAPL` or `aapl`) and positive integer quantity for each stock.
4. View the terminal portfolio summary table.
5. Enter `Y` to save the report to `output/portfolio_summary.txt` and `output/portfolio_summary.csv`.

---

## Sample Output

### Terminal Execution
```text
=======================================================
    WELCOME TO THE CODEALPHA STOCK PORTFOLIO TRACKER    
=======================================================

=============================================
           AVAILABLE STOCKS & PRICES          
=============================================
  AAPL     : $180.00
  TSLA     : $250.00
  GOOGL    : $140.00
  MSFT     : $330.00
  AMZN     : $170.00
  NVDA     : $950.00
  META     : $500.00
=============================================

How many different stocks do you own? 3

Please enter details for your 3 stock(s):

Enter Stock 1 symbol (e.g., AAPL): AAPL
Enter quantity for AAPL: 5
-> Successfully added 5 share(s) of AAPL @ $180/share.

Enter Stock 2 symbol (e.g., AAPL): TSLA
Enter quantity for TSLA: 2
-> Successfully added 2 share(s) of TSLA @ $250/share.

Enter Stock 3 symbol (e.g., AAPL): MSFT
Enter quantity for MSFT: 4
-> Successfully added 4 share(s) of MSFT @ $330/share.

----------------------------------------------------
Stock      Price        Quantity     Total Value   
----------------------------------------------------
AAPL       180          5            900           
TSLA       250          2            500           
MSFT       330          4            1320          
----------------------------------------------------
Total Portfolio Value = $2720
----------------------------------------------------

Save report? (Y/N): Y

Report saved successfully.

Thank you for using Stock Portfolio Tracker. Goodbye!
```

---

## Output Files

### 1. Text Summary (`output/portfolio_summary.txt`)
```text
=====================================================
             STOCK PORTFOLIO SUMMARY REPORT          
=====================================================
Date and Time: 2026-07-30 18:11:17
-----------------------------------------------------
Stock      Price ($)    Quantity   Investment Value ($)
-----------------------------------------------------
AAPL       180.00       5          900.00              
TSLA       250.00       2          500.00              
MSFT       330.00       4          1320.00             
-----------------------------------------------------
Grand Total Portfolio Value: $2,720.00
=====================================================
```

### 2. CSV Summary (`output/portfolio_summary.csv`)
```csv
Report Title,Stock Portfolio Summary
Date and Time,2026-07-30 18:11:17

Stock Symbol,Price ($),Quantity,Investment Value ($)
AAPL,180.00,5,900.00
TSLA,250.00,2,500.00
MSFT,330.00,4,1320.00

Grand Total,,,2720.00
```

---

## Python Concepts Used

| Concept | Application in Project |
| :--- | :--- |
| **Dictionaries (`dict`)** | Storing stock ticker symbols mapped to prices (`STOCK_PRICES`). |
| **Control Flow & Loops** | Iterating through stock entries with `while` and `for` loops. |
| **Functions (`def`)** | Modular breakdown into 7 distinct single-responsibility functions. |
| **Input / Output (`I/O`)** | Receiving console user inputs and printing formatted tables. |
| **File Operations** | Writing reports with file context managers (`with open(...)`). |
| **CSV Module** | Structured CSV file generation using `csv.writer`. |
| **Datetime Module** | Capturing current date and time via `datetime.now()`. |
| **Error Handling** | Catching `ValueError` exceptions and validating input data types. |
| **String Manipulation** | Formatted string literals (`f-strings`), `.strip()`, and `.upper()`. |

---

## Time Complexity

- **Input Collection (`get_stock_input`)**: $\mathcal{O}(N)$ where $N$ is the number of distinct stocks entered by the user. Lookups in `STOCK_PRICES` dictionary and duplicate checks using `set` operate in $\mathcal{O}(1)$ average time.
- **Portfolio Calculation (`calculate_portfolio`)**: $\mathcal{O}(N)$ linear iteration over line items.
- **Display & Export (`display_summary`, `save_txt`, `save_csv`)**: $\mathcal{O}(N)$ linear write pass over holdings data.
- **Overall Time Complexity**: $\mathcal{O}(N)$ Linear time.

---

## Space Complexity

- **Memory Usage**: $\mathcal{O}(N + M)$ where $N$ is the number of user-selected stocks and $M$ is the fixed number of available stocks ($M=7$).
- **File Storage**: $\mathcal{O}(N)$ proportional to the number of stock items written to disk.
- **Overall Space Complexity**: $\mathcal{O}(N)$ Linear space.

---

## Future Improvements

1. **Real-time Live API Integration**: Connect to financial APIs (e.g., Alpha Vantage, Yahoo Finance, or Finnhub) to fetch real-time market stock prices.
2. **Interactive GUI / Web Dashboard**: Build a Streamlit or Tkinter interface with dynamic charting capabilities using Matplotlib/Plotly.
3. **Database Integration**: Store historical portfolio records using SQLite or PostgreSQL.
4. **Multi-Currency Support**: Support currency conversion (USD, EUR, INR, GBP) based on exchange rates.
5. **Portfolio Performance Analytics**: Calculate profit/loss percentages, dividend yields, and risk metrics.

---

## Author

- **Intern Name**: CodeAlpha Python Intern
- **Program**: CodeAlpha Python Programming Internship
- **Project**: Stock Portfolio Tracker
