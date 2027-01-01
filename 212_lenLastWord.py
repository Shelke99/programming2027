def lenLastWord(s):
    n = len(s)
    i = n - 1
    len_count = 0
    space = " "
    while i > 0 and s[i] == space:
        i -= 1
    while i > 0 and s[i] != space:
        len_count += 1
        i -= 1
    return len_count
print(lenLastWord("Hello World Priyanka ")) 