# 1108. Defanging an IP Address (Easy)
# https://leetcode.com/problems/defanging-an-ip-address/
# Given a valid IPv4 address.
# Return it with every '.' replaced by '[.]'.

class Solution:
    def defangIPaddr(self, address: str) -> str:
        return address.replace('.', '[.]')
