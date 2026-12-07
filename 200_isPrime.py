# Write a program to check if a given number is prime or not.
class Solution:
    def isPrime(self,n):
        flag = 1
        for i in range(2,n + 1):
            if n % i != 0:
                flag = 0
                
        if flag == 1:
            print("is prime number", n)
        else:
            print("is not prime number", n)
s = Solution()
print(s.isPrime(2))