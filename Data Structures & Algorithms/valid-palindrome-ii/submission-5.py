class Solution:
    def validPalindrome(self, s: str) -> bool:
        # IF YOU CAN DELETE AT MOST ONE CHAR FROM IT
        
        reverse_s = s[::-1]
        if s == reverse_s:
            return True
        for i in range(len(s)): # look at bottom for example
            temp = s[:i] + s[i+1:]
            reverse_temp = temp[::-1]
            if temp == reverse_temp:
                return True
        return False


# Lets say we have s = "aadb" | Also this is splicing so s[start:stop:step]
# 
# we first find the len of s which is 4 for range(4) = 0,1,2,3
# then we get the s[:i] we stop at 0 (""), 1("a"), 2("aa"), 3("aad")
# then we have s[i+1:] so our range is (1,2,3,4); so it'll get everything after s[:i]
#               -> "adb", "db", "b", ""
# Combine them into temp, and we get the correct answer
# O(n^2) time, and O(n) Space