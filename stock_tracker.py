"""
SmartStock - Interactive Stock Portfolio Tracker
Offline educational project using manually defined sample prices.
No third-party packages are required.
"""

import csv
from datetime import datetime

STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 175.00,
    "MSFT": 420.00,
    "AMZN": 190.00,
}

COMPANIES = {
    "AAPL": "Apple",
    "TSLA": "Tesla",
    "GOOGL": "Alphabet",
    "MSFT": "Microsoft",
    "AMZN": "Amazon",
}


def banner():
    print("\n" + "=" * 68)
    print("                 📈 S M A R T S T O C K")
    print("              Portfolio Investment Tracker")
    print("=" * 68)
    print("  💰 Calculate  •  📊 Analyze  •  💾 Export")
    print("  ⚠️  Prices are manually defined sample prices.\n")


def pause():
    input("\nPress Enter to continue...")


def show_menu():
    print("""
┌──────────────────────────────────────────────────────────────────┐
│                         MAIN MENU                                │
├──────────────────────────────────────────────────────────────────┤
│  1. 📋 View Available Stocks                                    │
│  2. ➕ Add Stock to Portfolio                                    │
│  3. 📊 View Portfolio                                            │
│  4. ✏️  Update Holding                                           │
│  5. 🗑️  Remove Holding                                           │
│  6. 🔎 Search Stock                                              │
│  7. 📈 Portfolio Statistics                                      │
│  8. 💾 Export Portfolio                                          │
│  9. 🧹 Clear Portfolio                                           │
│  0. 🚪 Exit                                                      │
└──────────────────────────────────────────────────────────────────┘
""")


def display_stocks():
    print("\n┌────────┬──────────────────┬──────────────┐")
    print("│ Symbol │ Company          │ Price        │")
    print("├────────┼──────────────────┼──────────────┤")
    for symbol, price in STOCK_PRICES.items():
        print(f"│ {symbol:<6} │ {COMPANIES[symbol]:<16} │ ${price:>10.2f} │")
    print("└────────┴──────────────────┴──────────────┘")


def get_symbol(prompt="Enter stock symbol: "):
    while True:
        symbol = input(prompt).strip().upper()
        if symbol in STOCK_PRICES:
            return symbol
        if not symbol:
            print("❌ Input cannot be empty.")
        else:
            print(f"❌ '{symbol}' is not available. Choose from the listed stocks.")


def get_positive_quantity(prompt):
    while True:
        value = input(prompt).strip()
        try:
            quantity = int(value)
            if quantity <= 0:
                raise ValueError
            return quantity
        except ValueError:
            print("❌ Quantity must be a positive whole number.")


def calculate_value(symbol, quantity):
    return STOCK_PRICES[symbol] * quantity


def total_value(portfolio):
    return sum(calculate_value(s, q) for s, q in portfolio.items())


def add_stock(portfolio):
    print("\n➕ ADD STOCK")
    display_stocks()
    symbol = get_symbol()
    quantity = get_positive_quantity("Enter quantity: ")

    if symbol in portfolio:
        print(f"\n⚠️ {symbol} already exists with quantity {portfolio[symbol]}.")
        choice = input("Add this quantity to the existing holding? (Y/N): ").strip().upper()
        if choice != "Y":
            print("No changes made.")
            return
        portfolio[symbol] += quantity
    else:
        portfolio[symbol] = quantity

    value = calculate_value(symbol, portfolio[symbol])
    print(f"\n✅ {COMPANIES[symbol]} ({symbol}) added/updated successfully!")
    print(f"   Quantity: {portfolio[symbol]}")
    print(f"   Current sample price: ${STOCK_PRICES[symbol]:.2f}")
    print(f"   Holding value: ${value:.2f}")


def view_portfolio(portfolio):
    print("\n📊 MY PORTFOLIO")
    if not portfolio:
        print("📭 Your portfolio is currently empty.")
        print("Add a stock to start tracking your investment.")
        return

    total = total_value(portfolio)
    print("\n┌────────┬──────────────────┬────────┬────────────┬────────────┬──────────┐")
    print("│ Symbol │ Company          │ Qty    │ Price      │ Value      │ Alloc.   │")
    print("├────────┼──────────────────┼────────┼────────────┼────────────┼──────────┤")
    for symbol, quantity in portfolio.items():
        value = calculate_value(symbol, quantity)
        allocation = (value / total * 100) if total else 0
        print(
            f"│ {symbol:<6} │ {COMPANIES[symbol]:<16} │ {quantity:<6} "
            f"│ ${STOCK_PRICES[symbol]:>8.2f} │ ${value:>8.2f} │ {allocation:>6.2f}% │"
        )
    print("└────────┴──────────────────┴────────┴────────────┴────────────┴──────────┘")
    print(f"\n💰 Total Investment: ${total:,.2f}")
    print(f"📦 Different Stocks: {len(portfolio)}")
    print(f"🔢 Total Shares: {sum(portfolio.values())}")


def update_holding(portfolio):
    if not portfolio:
        print("\n📭 Portfolio is empty.")
        return
    print("\n✏️ UPDATE HOLDING")
    view_portfolio(portfolio)
    symbol = get_symbol("Enter stock symbol to update: ")
    if symbol not in portfolio:
        print(f"❌ {symbol} is not currently in your portfolio.")
        return
    quantity = get_positive_quantity("Enter new quantity: ")
    portfolio[symbol] = quantity
    print(f"✅ {symbol} quantity updated to {quantity}.")


def remove_holding(portfolio):
    if not portfolio:
        print("\n📭 Portfolio is empty.")
        return
    print("\n🗑️ REMOVE HOLDING")
    symbol = get_symbol("Enter stock symbol to remove: ")
    if symbol not in portfolio:
        print(f"❌ {symbol} is not currently in your portfolio.")
        return
    confirm = input(f"Remove {symbol} from your portfolio? (Y/N): ").strip().upper()
    if confirm == "Y":
        del portfolio[symbol]
        print(f"✅ {symbol} removed successfully.")
    else:
        print("No changes made.")


def search_stock():
    print("\n🔎 SEARCH STOCK")
    query = input("Search by symbol or company name: ").strip().lower()
    if not query:
        print("❌ Search cannot be empty.")
        return

    matches = [
        symbol for symbol, company in COMPANIES.items()
        if query in symbol.lower() or query in company.lower()
    ]

    if not matches:
        print("❌ No matching stock found.")
        return

    for symbol in matches:
        print(f"\n✅ {symbol} — {COMPANIES[symbol]}")
        print(f"   Sample Price: ${STOCK_PRICES[symbol]:.2f}")


def statistics(portfolio):
    print("\n📈 PORTFOLIO ANALYTICS")
    if not portfolio:
        print("📭 Your portfolio is currently empty.")
        return

    values = {s: calculate_value(s, q) for s, q in portfolio.items()}
    total = sum(values.values())
    largest = max(values, key=values.get)
    smallest = min(values, key=values.get)
    average = total / len(values)
    largest_allocation = values[largest] / total * 100 if total else 0

    print("┌──────────────────────────────────────────────────────────────┐")
    print(f"│ 💰 Total Investment   : ${total:,.2f}".ljust(63) + "│")
    print(f"│ 📦 Different Stocks   : {len(portfolio)}".ljust(63) + "│")
    print(f"│ 🔢 Total Shares       : {sum(portfolio.values())}".ljust(63) + "│")
    print(f"│ 🏆 Largest Holding    : {largest} ({COMPANIES[largest]})".ljust(63) + "│")
    print(f"│ 💎 Largest Value      : ${values[largest]:,.2f}".ljust(63) + "│")
    print(f"│ 📉 Smallest Holding   : {smallest} ({COMPANIES[smallest]})".ljust(63) + "│")
    print(f"│ 📊 Average Holding    : ${average:,.2f}".ljust(63) + "│")
    print(f"│ 📈 Largest Allocation : {largest_allocation:.2f}%".ljust(63) + "│")
    print("└──────────────────────────────────────────────────────────────┘")


def export_txt(portfolio):
    if not portfolio:
        print("\n📭 Nothing to export. Add stocks first.")
        return
    filename = "portfolio_report.txt"
    total = total_value(portfolio)
    with open(filename, "w", encoding="utf-8") as file:
        file.write("SMARTSTOCK PORTFOLIO REPORT\n")
        file.write("=" * 32 + "\n")
        file.write(f"Generated: {datetime.now():%Y-%m-%d %H:%M:%S}\n\n")
        for symbol, quantity in portfolio.items():
            value = calculate_value(symbol, quantity)
            allocation = value / total * 100
            file.write(f"{symbol} - {COMPANIES[symbol]}\n")
            file.write(f"Quantity: {quantity}\n")
            file.write(f"Price: ${STOCK_PRICES[symbol]:.2f}\n")
            file.write(f"Investment: ${value:.2f}\n")
            file.write(f"Allocation: {allocation:.2f}%\n\n")
        file.write("-" * 32 + "\n")
        file.write(f"TOTAL INVESTMENT: ${total:.2f}\n")
    print(f"\n✅ TXT report saved as {filename}")


def export_csv(portfolio):
    if not portfolio:
        print("\n📭 Nothing to export. Add stocks first.")
        return
    filename = "portfolio_report.csv"
    total = total_value(portfolio)
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Symbol", "Company", "Quantity", "Price", "Investment", "Allocation"])
        for symbol, quantity in portfolio.items():
            value = calculate_value(symbol, quantity)
            writer.writerow([
                symbol, COMPANIES[symbol], quantity,
                f"{STOCK_PRICES[symbol]:.2f}", f"{value:.2f}",
                f"{value / total * 100:.2f}%"
            ])
    print(f"\n✅ CSV report saved as {filename}")


def export_portfolio(portfolio):
    print("\n💾 EXPORT PORTFOLIO")
    print("1. Save as TXT")
    print("2. Save as CSV")
    print("3. Cancel")
    choice = input("Choose an option: ").strip()
    if choice == "1":
        export_txt(portfolio)
    elif choice == "2":
        export_csv(portfolio)
    elif choice == "3":
        print("Export cancelled.")
    else:
        print("❌ Invalid export option.")


def clear_portfolio(portfolio):
    if not portfolio:
        print("\n📭 Portfolio is already empty.")
        return
    confirm = input("\n⚠️ Remove ALL holdings? (Y/N): ").strip().upper()
    if confirm == "Y":
        portfolio.clear()
        print("✅ Portfolio cleared successfully.")
    else:
        print("No changes made.")


def main():
    portfolio = {}

    while True:
        banner()
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_stocks()
            pause()
        elif choice == "2":
            add_stock(portfolio)
            pause()
        elif choice == "3":
            view_portfolio(portfolio)
            pause()
        elif choice == "4":
            update_holding(portfolio)
            pause()
        elif choice == "5":
            remove_holding(portfolio)
            pause()
        elif choice == "6":
            search_stock()
            pause()
        elif choice == "7":
            statistics(portfolio)
            pause()
        elif choice == "8":
            export_portfolio(portfolio)
            pause()
        elif choice == "9":
            clear_portfolio(portfolio)
            pause()
        elif choice == "0":
            print("\n👋 Thanks for using SmartStock!")
            print("⚠️ Remember: this is an educational calculator using sample prices.")
            break
        else:
            print("\n❌ Invalid option. Please choose a number from 0 to 9.")
            pause()


if __name__ == "__main__":
    main()
