def reverse(nums):
    n = len(nums)
    for i in range(len(nums) // 2):
        nums[i], nums[n - i - 1] = nums[n- i - 1],nums[i]
    return nums

     
print(reverse([1,2,3,4,8,9,0]))