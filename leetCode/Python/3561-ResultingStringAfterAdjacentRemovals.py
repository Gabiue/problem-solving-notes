# 3561. Resulting String After Adjacent Removals (Medium)
# https://leetcode.com/problems/resulting-string-after-adjacent-removals/
# Keep removing the leftmost adjacent pair of letters that are consecutive
# in the circular alphabet ('a'-'b', 'z'-'a', either order); return what's left.

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for c in s:
            if stack:
                diff = abs(ord(stack[-1]) - ord(c))
                if diff == 1 or diff == 25:  # 25 covers 'a' and 'z'
                    stack.pop()
                    continue
            stack.append(c)

        return ''.join(stack)
