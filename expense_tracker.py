import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD",   # Replace with your MySQL password
        database="expense_tracker"
    )

    cursor = conn.cursor()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Spending")
        print("4. Exit")

        choice = input("Enter Choice: ")

        # Add Expense
        if choice == "1":
            date = input("Enter Date (YYYY-MM-DD): ")
            category = input("Enter Category: ")

            try:
                amount = float(input("Enter Amount: "))
            except ValueError:
                print("Please enter a valid amount.")
                continue

            sql = """
            INSERT INTO expenses(expense_date, category, amount)
            VALUES (%s, %s, %s)
            """

            cursor.execute(sql, (date, category, amount))
            conn.commit()

            print("Expense Added Successfully!")

        # View Expenses
        elif choice == "2":
            cursor.execute("SELECT * FROM expenses")
            records = cursor.fetchall()

            if len(records) == 0:
                print("\nNo expenses found.")
            else:
                print("\nID\tDATE\t\tCATEGORY\tAMOUNT")
                print("-" * 50)

                for row in records:
                    print(f"{row[0]}\t{row[1]}\t{row[2]}\t\t{row[3]}")

        # Total Spending
        elif choice == "3":
            cursor.execute("SELECT SUM(amount) FROM expenses")
            total = cursor.fetchone()[0]

            if total is None:
                total = 0

            print(f"\nTotal Spending = ₹{total}")

        # Exit
        elif choice == "4":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")

except mysql.connector.Error as err:
    print("Database Error:", err)

finally:
    if 'cursor' in locals():
        cursor.close()

    if 'conn' in locals() and conn.is_connected():
        conn.close()