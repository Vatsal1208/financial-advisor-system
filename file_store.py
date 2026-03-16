# Creates per user csv file
# file_store
import csv
import os
from datetime import datetime
from sqlalchemy import text
from database import engine

os.makedirs("saves", exist_ok=True)


class FileStore:
    def __init__(self, username_or_user):
        if hasattr(username_or_user, "username"):
            self.username = username_or_user.username
        else:
            self.username = str(username_or_user)
        self.csv_file = f"{self.username}_transactions.csv"
        self.create_csv()

    def create_csv(self):
        """Create user specified csv file"""
        try:
            with open(os.path.join("saves", self.csv_file), "x", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Amount", "Kind", "Note"])
                print(f"✅ CSV file created for user {self.username}!")
        except FileExistsError:
            print(f"⚠ CSV file already exists for user {self.username}.")
        except Exception as e:
            print(f"❌ Error creating CSV: {e}")

    def add_data(self, kind, amount, note):
        """Add data to user specific CSV file"""
        try:
            if kind not in ["income", "expense"]:
                print("⚠ Kind must be 'income' or 'expense'")
                return
            if amount <= 0:
                print("⚠ Amount must be positive")
                return

            date = datetime.now().strftime("%Y-%m-%d")

            with open(os.path.join("saves", self.csv_file), "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([date, amount, kind, note])
            print(f"✅ {kind.capitalize()} added for {self.username}: ₹{amount}")
        except Exception as e:
            print(f"❌ Error adding data: {e}")

    def read_csv(self):
        """Read and print the user CSV data without formatting"""
        try:
            with open(os.path.join("saves", self.csv_file), "r") as file:
                reader = csv.reader(file)
                print(f"\n--- ALL ENTRIES FOR {self.username} ---")
                for row in reader:
                    print(" ".join(row))
                print()
        except FileNotFoundError:
            print("❌ CSV file not found!")
        except Exception as e:
            print(f"❌ Error reading CSV: {e}")

    def insert_to_sql(self):
        """Insert user CSV data into MySQL TransactionsData table"""
        try:
            with open(os.path.join("saves", self.csv_file), "r") as file:
                reader = csv.DictReader(file)
                count = 0
                with engine.begin() as conn:
                    # Get user_id from users table
                    user_id_result = conn.execute(
                        text("SELECT id FROM users WHERE username = :username"),
                        {"username": self.username},
                    ).first()
                    if not user_id_result:
                        print(f"❌ User '{self.username}' not found in database!")
                        return

                    user_id = user_id_result[0]

                    for row in reader:
                        conn.execute(
                            text("""
                            INSERT INTO TransactionsData (user_id, date, amount, kind, note)
                            VALUES (:user_id, :date, :amount, :kind, :note)
                        """),
                            {
                                "user_id": user_id,
                                "date": row["Date"],
                                "amount": float(row["Amount"]),
                                "kind": row["Kind"],
                                "note": row["Note"],
                            },
                        )
                        count += 1
                print(
                    f"✅ Inserted {count} records into MySQL for user {self.username}!"
                )
        except FileNotFoundError:
            print("❌ CSV file not found!")
        except Exception as e:
            print(f"❌ Error inserting to SQL: {e}")

    def calculate_income_expense(self):
        """Calculate income, expense, and balance from user's CSV"""
        try:
            total_income = 0
            total_expense = 0

            with open(os.path.join("saves", self.csv_file), "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    amount = float(row["Amount"])
                    if row["Kind"] == "income":
                        total_income += amount
                    elif row["Kind"] == "expense":
                        total_expense += amount

            balance = total_income - total_expense

            print("\n" + "=" * 50)
            print(f"FINANCIAL SUMMARY FOR {self.username}")
            print("=" * 50)
            print(f"💰 Total Income:   ₹{total_income:,.2f}")
            print(f"💸 Total Expense:  ₹{total_expense:,.2f}")
            print(f"📊 Balance:        ₹{balance:,.2f}")
            print("=" * 50 + "\n")

            return total_income, total_expense, balance
        except FileNotFoundError:
            print(f"❌ CSV file not found for user {self.username}!")
            return 0, 0, 0
        except Exception as e:
            print(f"❌ Error calculating summary: {e}")
            return 0, 0, 0


def categorize_new(row):
    # Well Developed DBSCAN Cluster 1
    if row["cluster"] == 1 or row["gdpp"] > 30000:
        return "Well Developed"

    elif row["gdpp"] > 10000:
        return "Developed"

    elif row["gdpp"] >= 2500:
        return "Developing"

    else:
        return "Undeveloped"
