def calculate_bmi(weight, height):
    """Calculate BMI from weight (kg) and height (m)."""
    bmi = weight / (height ** 2)
    return round(bmi, 2)


def bmi_category(bmi):
    """Return BMI category based on BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi <= 24.9:
        return "Normal weight"
    elif bmi <= 29.9:
        return "Overweight"
    else:
        return "Obesity"


def main():
    print("=== BMI Calculator ===")

    while True:
        try:
            weight = float(input("Enter your weight (kg): "))
            height = float(input("Enter your height (m): "))

            bmi = calculate_bmi(weight, height)
            category = bmi_category(bmi)

            print(f"\nYour BMI is: {bmi}")
            print(f"Category: {category}\n")

        except ValueError:
            print("Please enter valid numbers.\n")
            continue

        answer = input("Do you want to calculate again? (yes/no): ").lower()

        if answer == "no":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()