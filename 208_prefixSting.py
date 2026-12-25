def prefiString(strs):
    m = len(strs[0])
    n = len(strs)
    for i in range(m):
        c = strs[0][i]
        for k in range(1,n):
            if i > len(strs[k]) or strs[k][i] != c:
                return strs[0][:i]
    return strs[0]
strs = ["flower", "flow", "flight"]
print(prefiString(strs))