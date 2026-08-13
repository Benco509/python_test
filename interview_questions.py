# Define the original string
original_string = "hello"

# Reverse the original string using the reversed() function
# Note: reversed() returns an object, not a string
reversed_string = reversed(original_string)

# Print the reversed string
# This will print an object, not the actual reversed string
print(reversed_string)


# Define the original string
original_string = "hello"

# Reverse the original string using the reversed() function
# and join the characters back together into a new string

reversed_string = ''.join(reversed(original_string))

# Print the reversed string
print(reversed_string)


# Function to check for palindrome
def is_palindrome(word):
    # Reverse the string using reversed() and join().
    reversed_str = ''.join(reversed(word))
    return word == reversed_str


# Test. Verification of is_palindrome function
def test_is_palindrome():
    # Define the input string
    input_str = "racecar"

    # Perform the palindrome check
    result = is_palindrome(input_str)

    # Check if the result is True for a palindrome
    assert result == True

    print("Test Passed! '" + input_str + "' is a palindrome.")


# Import the math module to access mathematical functions
import math

def compute_factorial(number):
    # Compute the factorial of "number" using Python's built-in factorial function from the math module.
    return math.factorial(number)

# Test. Verification of compute_factorial function
def test_compute_factorial():
    # Define the input number
    input_number = 5

    # Perform the factorial computation
    result = compute_factorial(input_number)

    # Check if the result is equal to the expected factorial value
    assert result == 120

    print("Test Passed! The factorial of " + str(input_number) + " is " + str(result))