# Expense Categorizer
# Author: Felix Kimiri
# Purpose: Validate, categorize, and review expenses.


def main():
    print("=== Expense Categorizer ===")

    # Collect user input
    description = input("Description: ").strip().lower()
    amount_text = input("Amount: ").strip()

    # Validate description
    if description == "":
        print("Error: Description cannot be empty.")
        return

    # Validate that amount contains only digits
    if not amount_text.isdigit():
        print("Error: Amount must be a whole number.")
        return

    amount = int(amount_text)

    # Validate that amount is greater than zero
    if amount <= 0:
        print("Error: Amount must be greater than 0.")
        return

    # Categorize expense
    if any(keyword in description for keyword in [
        "bus", "taxi", "fuel", "matatu", "uber", "train"
    ]):
        category = "Transport"

    elif any(keyword in description for keyword in [
        "lunch", "breakfast", "dinner", "groceries", "market", "food"
    ]):
        category = "Food"

    elif any(keyword in description for keyword in [
        "rent", "electricity", "water", "internet", "wifi", "gas"
    ]):
        category = "Utilities"

    else:
        category = "Other"

    # Flag expenses greater than KES 5000
    if amount > 5000:
        review_status = "FLAGGED FOR REVIEW"
    else:
        review_status = "NOT FLAGGED"

    # Display results
    print("\n=== Expense Summary ===")
    print(f"Amount: KES {amount}")
    print(f"Description: {description}")
    print(f"Category: {category}")
    print(f"Review Status: {review_status}")


if __name__ == "__main__":
    main()