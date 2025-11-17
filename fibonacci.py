import unittest

n = int(input("Input: "))
def fibo(n):
    szam = 1

    for i in range(n):
        szam = i + szam
    
    
    print("Return: ", szam)

fibo(n)

