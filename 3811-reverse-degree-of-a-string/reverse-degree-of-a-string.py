class Solution:
    def reverseDegree(self, s: str) -> int:
        total = 0 
        for i in range(len(s)):
            position = 26-(ord(s[i])-ord('a'))
            total += position *(i+1)
        return total 
        