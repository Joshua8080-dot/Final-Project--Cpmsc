"""
FinTrack - Personal Budget & Expense Tracker
CMPSC 131 Final Project
"""

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


class Transaction:
    """Represents one transaction."""

    def __init__(self, date: str, description: str, category: str, amount: float):
        self.date = date
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self) -> str:
        return self.date + "," + self.description + "," + self.category + "," + str(self.amount)

    def __str__(self) -> str:
        return f"{self.date:<12} {self.description:<25} {self.category:<15} ${self.amount:>10.2f}"


class BudgetTracker:
    """Stores transactions and budget limits."""

    def __init__(self):
        self.transactions = []
        self.budget_limits = {}

    # Milestone 1

    def load_from_file(self, filename: str) -> None:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line != "":
                    parts = line.split(",")

                    date = parts[0]
                    description = parts[1]
                    category = parts[2]
                    amount = float(parts[3])

                    self.transactions.append(
                        Transaction(date, description, category, amount)
                    )

        print("Transactions loaded successfully!")

    def add_transaction(self, date: str, description: str, category: str, amount: float) -> None:
        self.transactions.append(
            Transaction(date, description, category, amount)
        )

        print("Transaction added successfully!")

    def view_transactions(self) -> None:
        if len(self.transactions) == 0:
            print("No transactions available.")

        else:
            print(f"{'Date':<12} {'Description':<25} {'Category':<15} {'Amount':>11}")
            print("-" * 70)

            for transaction in self.transactions:
                print(transaction)

    # Milestone 2 - Category Summary

    def category_totals(self) -> dict:
        totals = {}

        for transaction in self.transactions:
            category = transaction.category

            if category not in totals:
                totals[category] = 0.0

            totals[category] = totals[category] + transaction.amount

        return totals

    def set_budget_limit(self, category: str, limit: float) -> None:
        self.budget_limits[category] = limit

        print("Budget limit updated successfully!")

    def print_category_summary(self) -> None:
        totals = self.category_totals()

        if len(totals) == 0:
            print("No transactions available.")
            return

        categories, matrix = self.build_monthly_matrix()

        print("\n===== Category Summary =====")
        print(f"{'Category':<20} {'Total':>12}")
        print("-" * 35)

        for category in totals:
            print(f"{category:<20} ${totals[category]:>11.2f}")

            if category in self.budget_limits:
                limit = self.budget_limits[category]

                for i in range(len(categories)):
                    if categories[i] == category:

                        for month in range(12):
                            spending = -matrix[i][month]

                            if spending > limit:
                                print("   * OVER BUDGET *", MONTHS[month])

    # Milestone 2 - Monthly Spending Matrix

    def build_monthly_matrix(self) -> tuple:
        categories = []

        for transaction in self.transactions:
            if transaction.category not in categories:
                categories.append(transaction.category)

        categories.sort()

        matrix = []

        for i in range(len(categories)):
            row = []

            for month in range(12):
                row.append(0.0)

            matrix.append(row)

        for transaction in self.transactions:
            month = int(transaction.date[0:2])

            for i in range(len(categories)):
                if categories[i] == transaction.category:
                    matrix[i][month - 1] = matrix[i][month - 1] + transaction.amount

        return categories, matrix

    def print_monthly_matrix(self) -> None:
        categories, matrix = self.build_monthly_matrix()

        if len(categories) == 0:
            print("No transactions available.")
            return

        print("\n===== Monthly Spending Matrix =====")

        print(f"{'Category':<16}", end="")

        for month in MONTHS:
            print(f"{month:>10}", end="")

        print()
        print("-" * 136)

        for i in range(len(categories)):
            print(f"{categories[i]:<16}", end="")

            for j in range(12):
                print(f"{matrix[i][j]:>10.2f}", end="")

            print()

    # Milestone 2 - Recursive Binary Search

    def find_transactions_by_date(self, target_date: str) -> list:
        sorted_transactions = sorted(
            self.transactions,
            key=lambda transaction: transaction.date[6:10]
            + transaction.date[0:2]
            + transaction.date[3:5]
        )

        target = target_date[6:10] + target_date[0:2] + target_date[3:5]

        def binary_search(low, high):
            if low > high:
                return -1

            middle = (low + high) // 2

            date = sorted_transactions[middle].date

            middle_date = date[6:10] + date[0:2] + date[3:5]

            if middle_date == target:
                return middle

            elif target < middle_date:
                return binary_search(low, middle - 1)

            else:
                return binary_search(middle + 1, high)

        position = binary_search(0, len(sorted_transactions) - 1)

        matches = []

        if position == -1:
            return matches

        left = position

        while left >= 0 and sorted_transactions[left].date == target_date:
            left = left - 1

        right = position

        while right < len(sorted_transactions) and sorted_transactions[right].date == target_date:
            right = right + 1

        for i in range(left + 1, right):
            matches.append(sorted_transactions[i])

        return matches

    # Milestone 3 - Refund Matching

    def find_refund_matches(self) -> list:
        sorted_transactions = sorted(
            self.transactions,
            key=lambda transaction: transaction.amount
        )

        matches = []

        left = 0
        right = len(sorted_transactions) - 1

        while left < right:
            purchase = sorted_transactions[left]
            refund = sorted_transactions[right]

            if purchase.amount >= 0 or refund.amount <= 0:
                break

            total = purchase.amount + refund.amount

            if abs(total) < 0.01:
                matches.append((purchase, refund))

                left = left + 1
                right = right - 1

            elif total < 0:
                left = left + 1

            else:
                right = right - 1

        return matches

    # Milestone 3 - Export Report

    def export_report(self, filename: str) -> None:
        totals = self.category_totals()
        categories, matrix = self.build_monthly_matrix()

        with open(filename, "w") as file:
            file.write("===== FinTrack Report =====\n\n")

            file.write("===== Category Summary =====\n")

            for category in totals:
                file.write(f"{category:<20} ${totals[category]:>11.2f}\n")

                if category in self.budget_limits:
                    for i in range(len(categories)):
                        if categories[i] == category:

                            for month in range(12):
                                if -matrix[i][month] > self.budget_limits[category]:
                                    file.write(
                                        "   * OVER BUDGET * " + MONTHS[month] + "\n"
                                    )

            file.write("\n===== Monthly Spending Matrix =====\n")

            file.write(f"{'Category':<16}")

            for month in MONTHS:
                file.write(f"{month:>10}")

            file.write("\n")

            for i in range(len(categories)):
                file.write(f"{categories[i]:<16}")

                for j in range(12):
                    file.write(f"{matrix[i][j]:>10.2f}")

                file.write("\n")

        print("Report exported successfully!")

    # Milestone 3 - Save Session

    def save_session(self, filename: str) -> None:
        with open(filename, "w") as file:
            file.write("TRANSACTIONS\n")

            for transaction in self.transactions:
                file.write(transaction.to_line() + "\n")

            file.write("BUDGETS\n")

            for category in self.budget_limits:
                file.write(
                    category + "," + str(self.budget_limits[category]) + "\n"
                )

        print("Session saved successfully!")

    # Milestone 3 - Load Session

    def load_session(self, filename: str) -> None:
        transactions = []
        budgets = {}
        section = ""

        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line == "TRANSACTIONS":
                    section = "transactions"

                elif line == "BUDGETS":
                    section = "budgets"

                elif line != "":
                    parts = line.split(",")

                    if section == "transactions":
                        transactions.append(
                            Transaction(
                                parts[0],
                                parts[1],
                                parts[2],
                                float(parts[3])
                            )
                        )

                    elif section == "budgets":
                        budgets[parts[0]] = float(parts[1])

        self.transactions = transactions
        self.budget_limits = budgets

        print("Session loaded successfully!")


def get_valid_amount(prompt: str) -> float:
    while True:
        amount = input(prompt)

        try:
            return float(amount)

        except ValueError:
            print("Invalid amount. Please enter a number.")


def main() -> None:
    tracker = BudgetTracker()

    while True:
        print("\n===== FinTrack Menu =====")
        print("1. Load transactions from file")
        print("2. View all transactions")
        print("3. Add a new transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set a budget limit")
        print("7. Find refund/purchase matches")
        print("8. Search for a transaction by date")
        print("9. Export report to file")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            filename = input("Enter filename: ").strip()

            try:
                tracker.load_from_file(filename)

            except FileNotFoundError:
                print("File not found.")

            except (ValueError, IndexError):
                print("Invalid transaction file format.")

        elif choice == "2":
            tracker.view_transactions()

        elif choice == "3":
            date = input("Enter date (MM/DD/YYYY): ").strip()
            description = input("Enter description: ").strip()
            category = input("Enter category: ").strip()

            amount = get_valid_amount("Enter amount: ")

            tracker.add_transaction(date, description, category, amount)

        elif choice == "4":
            tracker.print_category_summary()

        elif choice == "5":
            tracker.print_monthly_matrix()

        elif choice == "6":
            category = input("Enter category: ").strip()

            limit = get_valid_amount("Enter monthly budget limit: ")

            while limit < 0:
                print("Budget limit cannot be negative.")

                limit = get_valid_amount("Enter monthly budget limit: ")

            tracker.set_budget_limit(category, limit)

        elif choice == "7":
            matches = tracker.find_refund_matches()

            if len(matches) == 0:
                print("No refund matches found.")

            else:
                print("\n===== Possible Refund Matches =====")

                for purchase, refund in matches:
                    print("Purchase:", purchase)
                    print("Refund:  ", refund)
                    print()

        elif choice == "8":
            date = input("Enter date (MM/DD/YYYY): ").strip()

            matches = tracker.find_transactions_by_date(date)

            if len(matches) == 0:
                print("No transactions found.")

            else:
                print("\n===== Search Results =====")

                for transaction in matches:
                    print(transaction)

        elif choice == "9":
            filename = input("Enter report filename: ").strip()

            try:
                tracker.export_report(filename)

            except OSError:
                print("Could not write report file.")

        elif choice == "10":
            filename = input("Enter save filename: ").strip()

            try:
                tracker.save_session(filename)

            except OSError:
                print("Could not save session.")

        elif choice == "11":
            filename = input("Enter save filename to load: ").strip()

            try:
                tracker.load_session(filename)

            except FileNotFoundError:
                print("File not found.")

            except (ValueError, IndexError):
                print("Invalid session file format.")

        elif choice == "12":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
