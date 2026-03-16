# Main program interface shows login , register menu
# After login shows main menu and calls filestore func
from entry_model import *
from file_store import FileStore
from user import User


def display_auth_menu():

    print("\n╔════════════════════════════════════════╗")
    print("║    FINANCIAL ADVISOR - LOGIN           ║")
    print("╠════════════════════════════════════════╣")
    print("║  1. 🔏 Login                           ║")
    print("║  2. 📝 Register                        ║")
    print("║  3. 🚪 Exit                            ║")
    print("╚════════════════════════════════════════╝")


def display_menu():

    print("\n╔════════════════════════════════════════╗")
    print("║    FINANCIAL ADVISOR SYSTEM            ║")
    print("╠════════════════════════════════════════╣")
    print("║  1. 💰 Add Income                      ║")
    print("║  2. 💸 Add Expense                     ║")
    print("║  3. 📄 View CSV Data                   ║")
    print("║  4. 📊 Calculate Summary               ║")
    print("║  5. 💾 Save to MySQL                   ║")
    print("║  6. 🚪 Exit                            ║")
    print("╚════════════════════════════════════════╝")


def main():
    print("\n🎯 Welcome to Financial Advisor System!")

    while True:
        display_auth_menu()
        choice = input("\nChoice (1-3): ")

        if choice == "1":
            print("\n--- LOGIN ---")
            username = input("Username: ").strip()
            password = input("Password: ").strip()

            user = User.login(username, password)

            if user:
                file_store = FileStore(user.username)

                while True:
                    display_menu()
                    menu_choice = input("\nChoice (1-6): ")

                    try:
                        if menu_choice == "1":
                            print("\n--- ADD INCOME ---")
                            amount = float(input("Amount: ₹"))
                            note = input("Note: ")
                            file_store.add_data("income", amount, note)
                        elif menu_choice == "2":
                            print("\n--- ADD EXPENSE ---")
                            amount = float(input("Amount: ₹"))
                            note = input("Note: ")
                            file_store.add_data("expense", amount, note)
                        elif menu_choice == "3":
                            file_store.read_csv()
                        elif menu_choice == "4":
                            file_store.calculate_income_expense()
                        elif menu_choice == "5":
                            file_store.insert_to_sql()
                        elif menu_choice == "6":
                            print(f"\n✅ Goodbye, {user.username}!")
                            break
                        else:
                            print("❌ Invalid choice! Enter 1-6")
                    except ValueError:
                        print("❌ Invalid input! Enter valid numbers")
                    except Exception as e:
                        print(f"❌ Error: {e}")

        elif choice == "2":
            print("\n--- REGISTER ---")
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            confirm_password = input("Confirm Password: ").strip()

            if password != confirm_password:
                print("❌ Passwords don't match!")
                continue
            if len(password) < 6:
                print("❌ Password must be at least 6 characters!")
                continue
            if not username:
                print("❌ Username cannot be empty!")
                continue

            User.register(username, password)

        elif choice == "3":
            print("\n✅ Thank you for using Financial Advisor System!")
            print("💡 Tip: Always backup your data!\n")
            break

        else:
            print("❌ Invalid choice! Enter 1-3")


main()
