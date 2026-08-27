# 📈 SmartStock – Interactive Stock Portfolio Tracker

A professional, beginner-friendly Python console application for calculating and analyzing a stock portfolio using manually defined sample prices.

## Features
- View 5 predefined stocks
- Add multiple holdings
- Calculate investment values
- Portfolio allocation percentages
- Update and remove holdings
- Search stocks by symbol/company
- Portfolio analytics
- Export to TXT
- Export to CSV
- Input validation
- No external API, database, or third-party packages

## Stocks
AAPL (Apple) $180.00
TSLA (Tesla) $250.00
GOOGL (Alphabet) $175.00
MSFT (Microsoft) $420.00
AMZN (Amazon) $190.00

**Important:** Prices are hardcoded educational sample prices and are not live market data.

## Run
Requires Python 3.8+.

```bash
python stock_tracker.py
```

## Project Structure
```text
SmartStock/
├── stock_tracker.py
├── README.md
├── requirements.txt
└── .gitignore
```

`portfolio_report.txt` and `portfolio_report.csv` are generated when you use Export.

## Concepts Demonstrated
- Dictionaries
- Lists/comprehensions
- Strings
- Input/output
- Arithmetic
- Loops
- Conditional statements
- Functions
- File handling
- CSV handling
- Basic error validation

## Example
Enter `2` from the main menu, select `AAPL`, and enter `5`.

Investment value = 180 × 5 = **$900.00**

Then choose `3` to view the complete portfolio.
