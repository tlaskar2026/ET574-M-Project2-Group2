# Name: Taufiq Laskar
# GitHub: tlaskar2026
# QCC ID: 24684424
# Course: ET574 - Project II - Group 2
def sqrt(x):
    """
    Function name: sqrt
    Purpose: Calculate the square root of a number.
    Parameters: x - the number to find the square root of.
    Return value: The square root of x.
    """
    if x < 0:
        raise ValueError("Cannot calculate square root of a negative number")
    if x == 0:
        return 0
    
    guess = x

    for i in range(20):
        guess = (guess + x / guess) / 2

    return guess
