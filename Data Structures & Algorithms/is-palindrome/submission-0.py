class Solution:
    def isPalindrome(self, s: str) -> bool:
        st = list(s)
        res = ''
        for i in range(len(st)):
            if st[i].isalnum():
                res += st[i].lower()
        i = 0
        j = len(res) - 1
        while i <= j:
            if res[i] != res[j]:
                return False
            i+=1
            j-=1
        return True

        