import math

def rootfactorial(x):
    if type(x) != int:
        raise TypeError("x must be an integer")

    if x < 0:
        raise ValueError("x must be positive or zero")

    if x >= 20:
        raise ValueError("x must be less than 20")

    factorial_value = math.factorial(x)
    answer = math.sqrt(factorial_value)
    return answer