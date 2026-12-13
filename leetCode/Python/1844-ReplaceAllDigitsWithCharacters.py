# 1844. Replace All Digits with Characters (Easy)
# https://leetcode.com/problems/replace-all-digits-with-characters/
# Letters sit at even indices and digits at odd ones; replace each digit
# with the letter before it shifted forward by that digit.

class Solution:
    def replaceDigits(self, s: str) -> str:
        s_list = list(s)  # strings are immutable, lists aren't
        for i in range(1, len(s_list), 2):  # odd indices hold the digits
            s_list[i] = self.shift(s_list[i - 1], s_list[i])

        return ''.join(s_list)

    def shift(self, c: str, x: str) -> str:
        return chr(ord(c) + int(x))
