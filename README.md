# Python Expense Categorizer

## Project Overview

The **Python Expense Categorizer** is a command-line application developed in Python. It collects an expense description and amount from the user, validates the information, categorizes the expense using keywords, and flags high-value expenses for review.

The application was developed to demonstrate Python programming fundamentals including user input, string processing, validation, conditional statements, keyword matching, functions, and testing.

## Objectives

The application is designed to:

* Collect an expense description from the user.
* Collect an expense amount from the user.
* Reject invalid descriptions and amounts.
* Categorize expenses based on keywords.
* Identify expenses that require review.
* Provide clear and readable output.
* Demonstrate testing using valid, invalid, and boundary test cases.

## Features

* Empty description validation.
* Whole-number amount validation using `.isdigit()`.
* Positive amount validation.
* Keyword-based expense categorization.
* Four expense categories.
* High-value expense review flag.
* KES 5,000 boundary handling.
* Testing evidence for valid, invalid, and boundary cases.
* Additional local keywords such as `matatu` and `wifi`.

## Expense Categories

| Category      | Keywords                                                      |
| ------------- | ------------------------------------------------------------- |
| **Transport** | `bus`, `taxi`, `fuel`, `matatu`, `uber`, `train`              |
| **Food**      | `lunch`, `breakfast`, `dinner`, `groceries`, `market`, `food` |
| **Utilities** | `rent`, `electricity`, `water`, `internet`, `wifi`, `gas`     |
| **Other**     | Any description that does not match the categories above      |

## Input Validation

### Description Validation

The description cannot be empty.

For example:

```text
Description:
Amount: 1000
```

The program displays:

```text
Error: Description cannot be empty.
```

### Amount Validation

The amount must contain only digits. The application uses Python's `.isdigit()` method to validate the input.

For example:

```text
Description: taxi
Amount: abc
```

The program displays:

```text
Error: Amount must be a whole number.
```

The amount must also be greater than zero.

For example:

```text
Description: taxi
Amount: 0
```

The program displays:

```text
Error: Amount must be greater than 0.
```

Negative values such as `-500` are rejected because they are not digit-only input.

## Expense Review Rule

An expense is flagged for review when the amount is **greater than KES 5,000**.

The application uses:

```python
if amount > 5000:
    review_status = "FLAGGED FOR REVIEW"
else:
    review_status = "NOT FLAGGED"
```

Therefore:

|    Amount | Review Status      |
| --------: | ------------------ |
| KES 5,000 | NOT FLAGGED        |
| KES 5,001 | FLAGGED FOR REVIEW |

This boundary was specifically tested to confirm that KES 5,000 is not incorrectly flagged.

## Program Output

For a valid expense, the application displays:

* Expense amount
* Expense description
* Expense category
* Review status

Example:

```text
=== Expense Categorizer ===
Description: taxi
Amount: 500

=== Expense Summary ===
Amount: KES 500
Description: taxi
Category: Transport
Review Status: NOT FLAGGED
```

## Testing

The application was tested using valid inputs, invalid inputs, category tests, and boundary cases.

### Tests Performed

| Test | Scenario                 | Expected Result    |
| ---: | ------------------------ | ------------------ |
|    1 | Valid taxi expense       | Transport          |
|    2 | Empty description        | Rejected           |
|    3 | Non-numeric amount `abc` | Rejected           |
|    4 | Zero amount `0`          | Rejected           |
|    5 | Negative amount `-500`   | Rejected           |
|    6 | Amount `5000`            | Not flagged        |
|    7 | Amount `5001`            | Flagged for review |
|    8 | Groceries                | Food               |
|    9 | Wifi payment             | Utilities          |
|   10 | New shoes                | Other              |

All required validation and boundary cases were tested through the terminal.

Detailed testing evidence is available in:

```text
testing/test_results.txt
```

## How to Run the Application

### Requirements

* Python 3
* Visual Studio Code or another code editor
* Command Prompt or PowerShell

### Run the Program

Open a terminal in the project directory:

```powershell
python expense_categorizer.py
```

The program will prompt:

```text
Description:
Amount:
```

Enter the required information and the application will display the categorized expense and review status.

## Project Structure

```text
Expense categorizer/
│
├── expense_categorizer.py
├── README.md
│
└── testing/
    └── test_results.txt
```

## Technologies Used

* Python 3
* Visual Studio Code
* PowerShell
* Git
* GitHub

## Key Python Concepts Demonstrated

This project demonstrates practical use of:

* Variables
* Functions
* `input()`
* `.strip()`
* `.lower()`
* `.isdigit()`
* `int()`
* `if`, `elif`, and `else`
* Lists
* `any()`
* Conditional logic
* Formatted strings
* Input validation
* Boundary testing

## Learning Outcome

The project demonstrates the ability to build a small command-line application from requirements, validate user input, apply business rules, categorize data using keywords, test boundary conditions, document the solution, and prepare the project for version control and submission.
