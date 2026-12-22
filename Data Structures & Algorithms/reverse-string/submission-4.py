class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        return s.reverse()
        
        # fastest sol is just s.reverse() or s[:] = s[::-1] return s[:]