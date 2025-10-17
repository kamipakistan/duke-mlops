"""
This program demonstrates the use of Python's built-in argparse module 
to create a simple command-line calculator that adds two numbers.

Usage Example:
---------------
    python3 add_numbers.py 10 5
    python3 add_numbers.py 10 5 --verbose
"""

import argparse  # Import the argparse library for command-line argument parsing

# ------------------------------
# Create an ArgumentParser object
# ------------------------------
parser = argparse.ArgumentParser(
    description="This program adds two numbers and optionally provides verbose output."
)

# ------------------------------
# Define the expected arguments
# ------------------------------

# Positional argument 1: The first number to add
parser.add_argument('num1', type=int, help='The first number to add')

# Positional argument 2: The second number to add
parser.add_argument('num2', type=int, help='The second number to add')

# Optional argument: Verbose flag (can be used as -v or --verbose)
parser.add_argument(
    '-v', '--verbose',
    action='store_true',
    help='Increase output verbosity (prints an additional message after calculation).'
)

# ------------------------------
# Parse the command-line arguments
# ------------------------------
args = parser.parse_args()

# ------------------------------
# Perform the addition
# ------------------------------
result = args.num1 + args.num2

# Display the result
print(f'The sum of {args.num1} and {args.num2} is {result}')

# If verbose flag is set, print additional details
if args.verbose:
    print("Calculation completed successfully.")
