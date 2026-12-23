def reduceTC(nums):
    n = len(nums)
    for i in range(n):
        idx = abs(nums[i]) - 1

        if nums[idx] > 0:
            nums[idx] = -nums[idx]
        # print(nums)
    result = []
    for i in range(n):
        if nums[i] > 0:
            result.append(i + 1)
    return result
print(reduceTC([1,3,3,4,5,5,7,8]))