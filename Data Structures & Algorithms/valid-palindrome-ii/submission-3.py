class Solution:
    def validPalindrome(self, s: str) -> bool:
        # IF YOU CAN DELETE AT MOST ONE CHAR FROM IT
        
        reverse_s = s[::-1]
        if s == reverse_s:
            return True
        for i in range(len(s)):
        # Everything before index i + everything after index i
            temp = s[:i] + s[i+1:]
            reverse_temp = temp[::-1]
            if temp == reverse_temp:
                return True
        return False

