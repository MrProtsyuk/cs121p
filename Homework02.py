# This Program is the second assignment in the CS121P.2 Course in FA2024
# This program should prompt the user to input a kg value and convert it to lbs and ounces.

# User input
kilogram_input = float(input("Please enter the number of kilograms you wish to convert: "))

# Converting kg to ounces
ounce_conversion = float(kilogram_input * 35.27396195)
print(ounce_conversion)

# Turning ounce_conversion to lbs exactly
lb_exact_conversion = float(ounce_conversion / 16)

# Isolating just pounds
lb_approx_conversion = int(lb_exact_conversion)

# Calculating ounces leftover
ounces_left = (ounce_conversion - (lb_approx_conversion * 16))

# Print statement using f string
print(f"{kilogram_input} kilograms is {lb_approx_conversion} pounds and {ounces_left} ounces.")