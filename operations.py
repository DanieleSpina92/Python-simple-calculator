def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        if a == 0:
            return "Error: division 0/0 is indeterminate"
        else:
            return "Error: division by zero"
    return a / b
