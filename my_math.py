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

def area_of_circle(r):
    """
    Function name: area_of_circle
    Purpose: Calculate the area of a circle.
    Parameters: r - the radius of the circle.
    Return value: The area of the circle.
    """
    if r < 0:
        raise ValueError("Radius cannot be negative")

    return 3.14159 * r * r
