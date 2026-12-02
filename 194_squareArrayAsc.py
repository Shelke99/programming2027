class Solution:
    def sortedSquares(self, nums):
        l = 0
        h = len(nums) - 1
        w = len(nums) - 1
        ans = [0] * len(nums)
        for i in range(len(nums)):
            nums[i] = nums[i] * nums[i]
            # print(nums)

        # while l <= h:
        for i in range(len(nums)):
            if nums[l] > nums[h]:
                ans[w] = nums[l]
                l += 1
            else:
                ans[w] = nums[h]
                h -= 1
            w -= 1
        return ans

S = Solution()
print(S.sortedSquares([-3,0,1,2,4]))        