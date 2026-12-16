class Solution:
    def isValid(self, s: str) -> bool:
        char = {')': '(','}' : '{',']': '['}
        stack = []
        for ch in s:
            if ch in char:
                if not stack or stack[-1] != char[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
        return len(stack) == 0
        
        