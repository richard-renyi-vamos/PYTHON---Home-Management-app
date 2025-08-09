import json
import os
from datetime import datetime

# --- Constants ---
DATA_FILE = "home_data.json"

# --- Helper Functions ---

def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_date_input(prompt):
    """Gets a valid date from the user in YYYY-MM-DD format."""
    while True:
        date_str = input(prompt)
        if not date_str: # Allow empty input
            return None
        try:
            return datetime.strptime(date_str, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

def get_float_input(prompt):
    """Gets a valid float from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

# --- Main Application Class ---

class HomeManagementApp:
    """A console-based application to manage home tasks, expenses, and shopping."""

    def __init__(self, data_file):
        """Initializes the app and loads data from the file."""
        self.data_file = data_file
        self.data = {
            "tasks": [],
            "expenses": [],
            "shopping_list": []
        }
        self.load_data()

    def load_data(self):
        """Loads data from the JSON file."""
        try:
            with open(self.data_file, 'r') as f:
                self.data = json.load(f)
            print("Data loaded successfully.")
        except FileNotFoundError:
            print("No data file found. Starting with a fresh slate.")
            self.save_data() # Create the file for the first time
        except json.JSONDecodeError:
            print("Warning: Could not read data file. It might be corrupted.")

    def save_data(self):
        """Saves the current data to the JSON file."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.data, f, indent=4)
        except IOError as e:
            print(f"Error: Could not save data to file: {e}")

    def run(self):
        """The main loop for the application."""
        while True:
            clear_screen()
            print("--- Welcome to your Home Management Hub ---")
            print("\n1. Manage Tasks")
            print("2. Manage Expenses")
            print("3. Manage Shopping List")
            print("q. Quit and Save")

            choice = input("\nEnter your choice: ").lower()

            if choice == '1':
                self.manage_tasks()
            elif choice == '2':
                self.manage_expenses()
            elif choice == '3':
                self.manage_shopping_list()
            elif choice == 'q':
                self.save_data()
                print("\nYour data has been saved. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
                input("\nPress Enter to continue...")

    # --- Task Management ---
    def manage_tasks(self):
        while True:
            clear_screen()
            print("--- Task Manager ---")
            self.list_tasks()
            print("\n1. Add Task")
            print("2. Mark Task as Complete")
            print("3. Delete Task")
            print("b. Back to Main Menu")

            choice = input("\nEnter your choice: ").lower()
            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.complete_task()
            elif choice == '3':
                self.delete_task()
            elif choice == 'b':
                break

    def add_task(self):
        print("\n--- Add a New Task ---")
        description = input("Task Description: ")
        assigned_to = input("Assigned to (e.g., 'Anyone', 'John'): ")
        due_date = get_date_input("Due Date (YYYY-MM-DD, press Enter for none): ")
        if description:
            self.data['tasks'].append({
                "description": description,
                "assigned_to": assigned_to,
                "due_date": due_date,
                "completed": False
            })
            print("\nTask added successfully!")
        else:
            print("\nTask description cannot be empty.")
        input("Press Enter to continue...")

    def list_tasks(self):
        print("\n--- Current Tasks ---")
        tasks = self.data['tasks']
        if not tasks:
            print("No tasks yet!")
            return

        for i, task in enumerate(tasks):
            status = "[X]" if task['completed'] else "[ ]"
            due = f"(Due: {task['due_date']})" if task['due_date'] else ""
            assignee = f"[{task['assigned_to']}]" if task['assigned_to'] else ""
            print(f"{i+1}. {status} {task['description']} {assignee} {due}")

    def complete_task(self):
        self.list_tasks()
        try:
            task_num = int(input("\nEnter the number of the task to mark as complete: ")) - 1
            if 0 <= task_num < len(self.data['tasks']):
                self.data['tasks'][task_num]['completed'] = True
                print("\nTask marked as complete!")
            else:
                print("\nInvalid task number.")
        except ValueError:
            print("\nPlease enter a valid number.")
        input("Press Enter to continue...")

    def delete_task(self):
        self.list_tasks()
        try:
            task_num = int(input("\nEnter the number of the task to delete: ")) - 1
            if 0 <= task_num < len(self.data['tasks']):
                deleted_task = self.data['tasks'].pop(task_num)
                print(f"\nTask '{deleted_task['description']}' deleted.")
            else:
                print("\nInvalid task number.")
        except ValueError:
            print("\nPlease enter a valid number.")
        input("Press Enter to continue...")


    # --- Expense Management ---
    def manage_expenses(self):
        while True:
            clear_screen()
            print("--- Expense Tracker ---")
            self.list_expenses()
            print("\n1. Add Expense")
            print("2. Delete Expense")
            print("b. Back to Main Menu")

            choice = input("\nEnter your choice: ").lower()
            if choice == '1':
                self.add_expense()
            elif choice == '2':
                self.delete_expense()
            elif choice == 'b':
                break

    def add_expense(self):
        print("\n--- Add a New Expense ---")
        description = input("Expense Description: ")
        amount = get_float_input("Amount ($): ")
        category = input("Category (e.g., 'Groceries', 'Bills'): ")
        
        if description and category:
            self.data['expenses'].append({
                "description": description,
                "amount": amount,
                "category": category,
                "date": datetime.now().strftime("%Y-%m-%d")
            })
            print("\nExpense added successfully!")
        else:
            print("\nDescription and category cannot be empty.")
        input("Press Enter to continue...")
        
    def list_expenses(self):
        print("\n--- Recent Expenses ---")
        expenses = self.data['expenses']
        if not expenses:
            print("No expenses logged yet!")
            return
            
        total_expenses = 0.0
        for i, expense in enumerate(expenses):
            print(f"{i+1}. {expense['date']} - ${expense['amount']:.2f} - {expense['description']} ({expense['category']})")
            total_expenses += expense['amount']
        
        print("---------------------------------")
        print(f"Total Expenses: ${total_expenses:.2f}")


    def delete_expense(self):
        self.list_expenses()
        try:
            expense_num = int(input("\nEnter the number of the expense to delete: ")) - 1
            if 0 <= expense_num < len(self.data['expenses']):
                deleted_expense = self.data['expenses'].pop(expense_num)
                print(f"\nExpense '{deleted_expense['description']}' deleted.")
            else:
                print("\nInvalid expense number.")
        except ValueError:
            print("\nPlease enter a valid number.")
        input("Press Enter to continue...")


    # --- Shopping List Management ---
    def manage_shopping_list(self):
        while True:
            clear_screen()
            print("--- Shopping List ---")
            self.list_shopping_items()
            print("\n1. Add Item")
            print("2. Remove Item")
            print("b. Back to Main Menu")

            choice = input("\nEnter your choice: ").lower()
            if choice == '1':
                self.add_shopping_item()
            elif choice == '2':
                self.remove_shopping_item()
            elif choice == 'b':
                break

    def add_shopping_item(self):
        item = input("\nItem to add to shopping list: ")
        if item:
            self.data['shopping_list'].append(item)
            print(f"'{item}' added to the list.")
        else:
            print("Item cannot be empty.")
        input("Press Enter to continue...")
        
    def list_shopping_items(self):
        print("\n--- Items to Buy ---")
        items = self.data['shopping_list']
        if not items:
            print("Your shopping list is empty. Hooray!")
            return
            
        for i, item in enumerate(items):
            print(f"{i+1}. {item}")
            
    def remove_shopping_item(self):
        self.list_shopping_items()
        try:
            item_num = int(input("\nEnter the number of the item to remove: ")) - 1
            if 0 <= item_num < len(self.data['shopping_list']):
                removed_item = self.data['shopping_list'].pop(item_num)
                print(f"'{removed_item}' removed from the list.")
            else:
                print("Invalid item number.")
        except ValueError:
            print("Please enter a valid number.")
        input("Press Enter to continue...")


# --- Main Execution ---
if __name__ == "__main__":
    app = HomeManagementApp(DATA_FILE)
    app.run()
