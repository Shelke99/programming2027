def findDisapperingNum(nums):
    n = len(nums)
    ans = []
    for i in range(1, n + 1):
        if i not in nums:
            ans.append(i)
    return ans
print(findDisapperingNum([1,3,2,6,4,5,7,8]))