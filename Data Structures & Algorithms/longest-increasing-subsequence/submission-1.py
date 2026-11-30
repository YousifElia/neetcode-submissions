class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        Cache = [1] * len(nums)

        for i in range(len(nums) -1, -1, -1):
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    Cache[i] = max(Cache[i], 1 + Cache[j])
        return max(Cache)