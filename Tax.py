def calculate_tax(status, income):
    """Calculate tax based on 2009 tax brackets"""

    # Define tax brackets: [upper_limit, rate]
    # Using None for the last bracket's upper limit
    brackets = {
        0: [  # Single
            (8350, 0.10),
            (33950, 0.15),
            (82250, 0.25),
            (171550, 0.28),
            (372950, 0.33),
            (None, 0.35)
        ],
        1: [  # Married Filing Jointly or Qualifying Widow(er)
            (16700, 0.10),
            (67900, 0.15),
            (137050, 0.25),
            (208850, 0.28),
            (372950, 0.33),
            (None, 0.35)
        ],
        2: [  # Married Filing Separately
            (8350, 0.10),
            (33950, 0.15),
            (68525, 0.25),
            (104425, 0.28),
            (186475, 0.33),
            (None, 0.35)
        ],
        3: [  # Head of Household
            (11950, 0.10),
            (45500, 0.15),
            (117450, 0.25),
            (190200, 0.28),
            (372950, 0.33),
            (None, 0.35)
        ]
    }

    tax = 0
    prev_limit = 0

    for upper_limit, rate in brackets[status]:
        if upper_limit is None:
            # Last bracket - tax all remaining income
            tax += (income - prev_limit) * rate
            break
        elif income <= upper_limit:
            # Income falls within this bracket
            tax += (income - prev_limit) * rate
            break
        else:
            # Income exceeds this bracket - tax the full bracket
            tax += (upper_limit - prev_limit) * rate
            prev_limit = upper_limit

    return tax


def main():
    """Main program to prompt user and calculate tax"""

    # Define filing status names for display
    status_names = {
        0: "Single",
        1: "Married Filing Jointly or Qualifying Widow(er)",
        2: "Married Filing Separately",
        3: "Head of Household"
    }

    print("2009 Federal Income Tax Calculator")
    print("=" * 50)
    print("Filing Status:")
    print("  0 - Single")
    print("  1 - Married Filing Jointly or Qualifying Widow(er)")
    print("  2 - Married Filing Separately")
    print("  3 - Head of Household")
    print()

    # Get filing status
    while True:
        try:
            status = int(input("Enter your filing status (0-3): "))
            if status in [0, 1, 2, 3]:
                break
            else:
                print("Error: Please enter 0, 1, 2, or 3")
        except ValueError:
            print("Error: Please enter a valid number")

    # Get taxable income
    while True:
        try:
            income = float(input("Enter your taxable income: $"))
            if income >= 0:
                break
            else:
                print("Error: Income cannot be negative")
        except ValueError:
            print("Error: Please enter a valid number")

    # Calculate tax
    tax = calculate_tax(status, income)

    # Display results
    print()
    print("=" * 50)
    print(f"Filing Status: {status_names[status]}")
    print(f"Taxable Income: ${income:,.2f}")
    print(f"Federal Income Tax: ${tax:,.2f}")
    print("=" * 50)


if __name__ == "__main__":
    while True:
        main()
        print()
        repeat = input("Would you like to calculate another tax? (yes/no): ").lower()
        if repeat not in ['yes', 'y']:
            print("Thank you for using the 2009 Federal Income Tax Calculator!")
            break
        print("\n" + "=" * 50 + "\n")