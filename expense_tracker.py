print("=== Expense Tracker ===")
import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


expenses = load_expenses()
while True:
    print("\n=== Expense Tracker ===")
    print("1. Add Expense")
    print("2. view expenses")
    print("3. total expense")
    print("4. Number of Expenses")
    print("5. Search By Category")
    print("6. delete expense")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter expense amount: "))
        category = input("Enter category: ")
        description = input("Enter description: ")

        expense = {
            "amount": amount,
            "category": category,
            "description": description
        }

        expenses.append(expense)

        print("Expense added successfully!")
        print(expenses)

    elif choice == "2":
       print("\nYour Expenses:")

       for expense in expenses:
        print("Amount:", expense["amount"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])
        print("-------------------")

    elif choice == "3":
        total = 0

        for expense in expenses:
           total += expense["amount"]

        print("Total Expenses:", total)
    elif choice == "4":
        print("Number of expenses:", len(expenses))
    elif choice == "5":
        search_category = input("Enter category to search: ")

        found = False

        for expense in expenses:
          if expense["category"] == search_category:
            found = True

            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("Description:", expense["description"])
            print("-------------------")

          if not found:
            print("No expenses found in this category.")
    elif choice =="6":
       delete_category = input("Enter the category to clear: ")
       original_count = len(expenses)
    
    
       expenses = [exp for exp in expenses if exp["category"].lower() != delete_category.lower()]
    
       deleted_count = original_count - len(expenses)
       if deleted_count > 0:
         print(f"Successfully deleted {deleted_count} expense(s) from '{delete_category}'.")
       else:
         print("No expenses found in that category.")
      
    elif choice =="7":
       print("saving your data...")
       save_expenses(expenses)
       print("Data saved successfully.Goodbye!")
       break