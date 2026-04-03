import csv
import os
from datetime import datetime

#CSV_FILE = name of file where data is stored
#FIELDS = column names
CSV_FILE = "expenses.csv"
FIELDS = ["date" , "amount" , "category" , "description"] 



# Go to the file, read all past expenses, and bring them into the program.
def load_expenses():
    # create a empty list 
    expense = []
    # check if file exist
    if os.path.exists(CSV_FILE):
        # if YES -> open file , read each row as dictionary and add to list
        with open(CSV_FILE, newline="", encoding="utf-8") as f: 
            reader = csv.DictReader(f)  
            for row in reader: 
                expense.append(row) 
    return expense


# Take everything in memory and store it safely in the file.
def save_expenses(expenses):
    # open file in write mode (old data will be replaced)
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        # write column names first and then write all expenses as rows
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


# Ask user for a new expense and save it
def add_expense(expenses):
    print("\n--- Add Expense ---")
    # ask for amount with input validation you can also add limit
    while True:
        try:
            amount = float(input("Amount: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    # category and description , again with input validation 
    category = input("Category: ").strip().upper()
    while not category:
        category = input("Category (required): ").strip().upper()

    description = input("Description: ").strip()
    while not description:
         description = input("Description (required): ").strip()    

    # creating a expence recordd in dictionary format
    expense = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "amount": f"{amount:.2f}",
        "category": category,
        "description": description,
    }

    # save it 
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense saved.")
 
# Display all expenses in a nice format, along with the total amount spendt.
def view_expenses(expenses):
    print("\n--- All Expenses ---")
    
    # check if there's expense if YES show follwing message
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    # print table header
    col_widths = {"date": 16, "amount": 10, "category": 15, "description": 30}
    header = (
        f"{'Date':<{col_widths['date']}}"
        f"{'Amount':>{col_widths['amount']}}"
        f"  {'Category':<{col_widths['category']}}"
        f"  {'Description':<{col_widths['description']}}"
    )
    print(header)
    print("-" * len(header))
    total = 0.0

    # print each expense and calculate total
    for e in expenses:
        amount = float(e["amount"])
        total += amount
        print(
            f"{e['date']:<{col_widths['date']}}"
            f"{amount:>{col_widths['amount']}.2f}"
            f"  {e['category']:<{col_widths['category']}}"
            f"  {e['description']:<{col_widths['description']}}"
        )
    print("-" * len(header))
    print(f"{'Total:':<{col_widths['date']}}{total:>{col_widths['amount']}.2f}")
 
 
def main():
    # load previous data
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} expense(s) from {CSV_FILE}." if expenses else "Starting fresh — no existing data found.")
 
    # show you menu 
    menu = """
=== Expense Tracker ===
1. Add expense
2. View all expenses
3. Quit
"""
    # run a loop till user decide to exit 
    while True:
        print(menu, end="")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")
 
 
if __name__ == "__main__":
    main()
