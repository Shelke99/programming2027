def reverseString(s):
    n = len(s)
    # s = list(r)
    
    
    for i in range(n // 2):
        s[i],s[n - i - 1] = s[n - i - 1],s[i]
    return s
print(reverseString(['s','r']))
# list()-- seperate the string into  indivual character 
# split() -- seperate the string into word