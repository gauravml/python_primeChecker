from sympy import isprime
num = int(input("Enter a number that is integer but greater than 1: "))  
  
if num > 1:  
   for i in range(2,num):  
       if isprime(i):
         print("prime")
