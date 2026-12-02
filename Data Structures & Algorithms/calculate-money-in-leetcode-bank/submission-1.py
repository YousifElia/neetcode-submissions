class Solution:
    def totalMoney(self, n: int) -> int:
        pass
        start = 0
        result = 0

        for i in range(n):
            if i % 7 == 0:
                start += 1
            result = result + start + i % 7
        return result