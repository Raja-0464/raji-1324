def product_n(n):
    if n<=1:
        return 10
    return n + product_n(n-1)
n=int(input())
print(product_n(n))