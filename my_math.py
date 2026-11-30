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



# Name: Sean Plisner
# GitHub: SeanPlisner
# QCC ID: 24363905
# Course: ET574 - Project II - Group 2

def factorial(n):
    """
    Function: factorial
    Purpose: Calculate the factorial of a number.
    Parameters: n - a non-negative integer.
    Returns: The factorial of n.
    """

    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Input must be an integer")

    if n < 0:
        raise ValueError("Input cannot be negative")

    result = 1

    for number in range(1, n + 1):
        result = result * number

    return result


# Name: Sean Plisner
# GitHub: SeanPlisner
# QCC ID: 24363905
# Course: ET574 - Project II - Group 2

def area_of_rectangle(length, width):
    """
    Function: area_of_rectangle
    Purpose: Calculate the area of a rectangle.
    Parameters: length - length of rectangle.
                width - width of rectangle.
    Returns: The area of the rectangle.
    """

    if not isinstance(length, (int, float)) or isinstance(length, bool):
        raise TypeError("Length must be a number")

    if not isinstance(width, (int, float)) or isinstance(width, bool):
        raise TypeError("Width must be a number")

    if length < 0 or width < 0:
        raise ValueError("Dimensions cannot be negative")

    area = length * width 

    return area


