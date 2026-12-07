# Create a function that determines whether a number is "Oddish" or "Evenish". A number is Oddish if
# the sum of all of its digits is odd, and a number is Evenish if the sum of all of its digits is even. If a
# number is Oddish, return Oddish. Otherwise, return Evenish. For example: 121 is Evenish, since 1 +
# 2 + 1 = 4, and 45 is Oddish because 4+5=9.

def oddish(n):
    ans = 0
    while n > 0:
        temp = n % 10
        ans += temp
        n = n // 10
    # return ans
# def isOddish(n):
    # isodd = oddish(n)
    if ans % 2 != 0:
        return 'Oddish' 
    return 'evimish'
print(oddish(126)) 