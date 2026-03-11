"""
Program Filename: hw3_part2_quality_control.py
Author: JOSHITHA DAVILLURU
Date: 9 Feb 2026
Description:
    Collect 5 sample measurements and the target process parameters (mu and sigma).
    Compute the sample mean and the expected range using mu ± (3*sigma/sqrt(5)).
    Report whether the sample mean is below, within, or above the expected range.
    If any input is not numeric or is <= 0, print an error message and terminate.
"""

import math


def get_positive_float(prompt):
    """
    Prompts the user for a numeric value greater than 0.
    Terminates the program if the input is invalid.
    """
    try:
        value = float(input(prompt))
    except ValueError:
        print("INPUT ERROR: value must be a number greater than 0.")
        raise SystemExit

    if value <= 0:
        print("INPUT ERROR: value must be a number greater than 0.")
        raise SystemExit

    return value


def main():
    ####################### ----- Constants -----
    n = 5

    #######################----- Get inputs -----
    x1 = get_positive_float("Enter sample measurement x1 (> 0): ")
    x2 = get_positive_float("Enter sample measurement x2 (> 0): ")
    x3 = get_positive_float("Enter sample measurement x3 (> 0): ")
    x4 = get_positive_float("Enter sample measurement x4 (> 0): ")
    x5 = get_positive_float("Enter sample measurement x5 (> 0): ")

    mu = get_positive_float("Enter goal average mu (> 0): ")
    sigma = get_positive_float("Enter goal standard deviation sigma (> 0): ")

    ######################## ----- Compute mean -----
    xbar = (x1 + x2 + x3 + x4 + x5) / n

    ######################### ----- Compute bounds -----
    margin = 3 * sigma / math.sqrt(n)
    lower_bound = mu - margin
    upper_bound = mu + margin

    ######################### ----- Output results -----
    print("\n--- Quality Control Results ---")
    print(f"Lower Bound:   {lower_bound:.3f}")
    print(f"Sample Mean:   {xbar:.3f}")
    print(f"Upper Bound:   {upper_bound:.3f}")

    ######################### ----- Classification -----
    if xbar < lower_bound:
        print("Result: BELOW expected range.")
    elif xbar > upper_bound:
        print("Result: ABOVE expected range.")
    else:
        print("Result: WITHIN expected range.")


if __name__ == "__main__":
    main()