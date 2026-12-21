# 1096. Brace Expansion II (Hard)
# https://leetcode.com/problems/brace-expansion-ii/
# An expression is a letter, a comma list in braces (union of options),
# or expressions written side by side (every concatenation of one word from each).
# Return the sorted list of distinct words the expression represents.

class Solution:
    def braceExpansionII(self, expression: str) -> list[str]:
        s, i = expression, 0  # i = next character to read, shared by both helpers

        def union() -> set[str]:  # parts separated by commas: join their sets
            nonlocal i
            words = concat()
            while i < len(s) and s[i] == ",":
                i += 1
                words |= concat()
            return words

        def concat() -> set[str]:  # chunks side by side: every combination
            nonlocal i
            words = {""}
            while i < len(s) and s[i] not in ",}":
                if s[i] == "{":
                    i += 1  # skip "{"
                    chunk = union()
                    i += 1  # skip the matching "}"
                else:
                    chunk = {s[i]}
                    i += 1
                words = {a + b for a in words for b in chunk}
            return words

        return sorted(union())
