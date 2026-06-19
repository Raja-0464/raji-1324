def factorial(n):
    if n==3:
        return 6
    return n * factorial(n-1)
n=int(input())

print(factorial(n))
