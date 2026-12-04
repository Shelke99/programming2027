class Solution:
    def validAnagram(self, s, t):
        d = {}
        d1 = {}
        for i in s:
            d[i] = d.get(i, 0) + 1
        for j in t:
            d1[j] = d1.get(j, 0) + 1
        return d == d1
s = Solution()
print(s.validAnagram('anagram', 'nagaram'))