import os

# --- Calculation Logic ---
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ZeroDivisionError("Error: Division by zero is not allowed.")
    return x / y

# --- Helper Functions ---
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_number_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

# --- Main Application Loop ---
def main():
    while True:
        clear_screen()
        print("=== SYNTECXHUB SIMPLE CALCULATOR ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        print("====================================")
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '5':
            print("\nThank you for using the Calculator. Goodbye!")
            break
            
        if choice in ['1', '2', '3', '4']:
            print()
            num1 = get_number_input("Enter the first number: ")
            num2 = get_number_input("Enter the second number: ")
            
            try:
                if choice == '1':
                    result = add(num1, num2)
                    print(f"\nResult: {num1} + {num2} = {result}")
                elif choice == '2':
                    result = subtract(num1, num2)
                    print(f"\nResult: {num1} - {num2} = {result}")
                elif choice == '3':
                    result = multiply(num1, num2)
                    print(f"\nResult: {num1} * {num2} = {result}")
                elif choice == '4':
                    result = divide(num1, num2)
                    print(f"\nResult: {num1} / {num2} = {result}")
            except ZeroDivisionError as e:
                print(f"\n{e}")
                
            input("\nPress Enter to return to the menu...")
        else:
            input("\nInvalid choice! Press Enter to try again...")

if __name__ == "__main__":
    main()
