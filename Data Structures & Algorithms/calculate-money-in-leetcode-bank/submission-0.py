class Solution:
    def totalMoney(self, n: int) -> int:
        pass
        day, deposit = 0,1
        result = 0

        while day < n:
            result += deposit
            deposit += 1
            day += 1

            if day % 7 == 0:
                deposit = 1 + day // 7
        return result

# n (n+1) / 2
# if n > 7 ; restart the process then calculate (n+1)/2 - 1



# n = 15 
# Day 1 - 7:n=7 n (n+1) / 2 ; 28
# Day 8 - 14:n=8 n (n+1) / 2 ; 28 + 7  | 2+3+4+5+6+7+8
# Day 
#  
#  