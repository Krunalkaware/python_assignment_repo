# Unit 2 - Q3: Recursive Functions
# A recursive function calls itself.


def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"
    if n == 0 or n == 1:       # Base condition
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]

    series = fibonacci(n - 1)
    if n == 2:
        series.append(1)
    else:
        series.append(series[-1] + series[-2])
    return series


number = int(input("Enter a number for factorial: "))
print("Factorial:", factorial(number))

terms = int(input("Enter number of Fibonacci terms: "))
print("Fibonacci series:", fibonacci(terms))
