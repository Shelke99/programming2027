# Write a Python program to find the numbers in a given list whose sum of digits is > 0, where the first
# digit can be negative.
class Solution:
    def sod(self,i):
        sm = 0
        isNegative = False
        if i == 0:
            return 0
        if i < 0:
            i *= -1
            isNegative = True
        temp = 0
        while i > 0:
            
            temp = i % 10
            sm += temp
            i = i // 10
        if isNegative == True:
            sm -= temp * temp


        return sm
    def sumOfDigitPositive(self,nums):
        ans = []
        for i in nums:
            
            digit_sum = self.sod(i)
            if digit_sum > 0:
                ans.append(i)
        return ans    
     
s = Solution()
print(s.sumOfDigitPositive([-222,1254,234,888,-10,0,-12,-42]))
            
