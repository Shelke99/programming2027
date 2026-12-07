def countDigit(n,d):

    count = 0
    while n > 0:
        temp = n % 10
        #1232
        if temp == d:
            count += 1
        n = n // 10

    return count

def createList(n):
    nums = [0] * 10
    while n > 0:
        digit = n % 10
        nums[digit] += 1
        # print(nums)
        n = n // 10
    return nums 

def isAuto(n):
    arr = createList(n)
    for i in range(0, 10):
        getCount = countDigit(n, i)

        if getCount != arr[i]:
            return False
    return True

print(isAuto(5120001000))





# print(getDigit(1232))
# print(countDigit(1232, 2))

