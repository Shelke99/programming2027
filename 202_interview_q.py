# remove duplicate from the list
def deDuplicate(nums):
    lst = []
    for i in nums:
        if i not in lst:
            lst.append(i)
    return lst
print(deDuplicate([1,2,2,3,4,5,5]))