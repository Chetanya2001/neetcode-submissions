class Solution:
    def scoreOfString(self, s: str) -> int:
        result = 0
        for i in range(len(s)-1):
            result += abs(int(ord(s[i])- int(ord(s[i+1]))))
        return result