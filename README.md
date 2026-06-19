# 💰 Simple Expense Tracker

A terminal-based Python application built for my **B.Tech First Year Project** to help users track and manage their daily expenses.

---

## 🎯 What it Does (Features)
This program opens a simple menu in the terminal with 7 choices:
1. **Add Expense:** Saves the amount, category, and a short description of an expense.
2. **View Expenses:** Displays a list of all your recorded expenses.
3. **Total Expense:** Calculates and shows the total amount of money spent.
4. **Number of Expenses:** Shows how many total entries you have logged.
5. **Search by Category:** Lets you type a category (like "Food") to see only those expenses.
6. **Delete Expense:** Lets you clear out all expenses from a specific category.
7. **Exit:** Saves everything safely and closes the program.

---

## 🛠️ How it Was Made (Technical Logic)

* **Language:** Python 3
* **Storage (JSON Database):** Instead of losing data when the program closes, it saves everything into a local file named `expenses.json` using Python's built-in `json` library.
* **The Menu Loop:** Uses a `while True` loop to keep the program running continuously until you choose to exit.
* **Smart Deletion:** Uses a Python **List Comprehension** to instantly filter out and delete unwanted expenses by matching the category name.

---

## 💻 How to Run It
1. Download `expense_tracker.py` and `expenses.json` into the same folder.
2. Open your terminal and run:
   ```bash
   python expense_tracker.py
