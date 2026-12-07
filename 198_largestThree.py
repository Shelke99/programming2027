class Solution:
#     Write a Python program to find the largest three numbers from a given list of numbers.
#     Write a Python program to find the largest three numbers from a given list of numbers. Do not use
# inbuilt functions.
    def largestThree(self, nums):
#         ans = []
#         for i in range(1,4):
#             ans.append(nums[-i])
            
#         return ans 
          
        ans = []
        for j in range(len(nums)):
            for i in range(len(nums) - 1 - j):

                if nums[i] >  nums[i + 1]:
                    # nums[i], nums[i + 1]
                    nums[i], nums[i + 1] = nums[i + 1],nums[i]
        # return nums
        ans = []
        for i in range(1,4):
                ans.append(nums[-i])
        return ans
        
          

            
            



     
s = Solution()
print(s.largestThree([11,9,3,4,5,6,7,8]))

