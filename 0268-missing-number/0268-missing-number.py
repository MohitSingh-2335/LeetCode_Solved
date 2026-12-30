class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        num = list(range(n + 1))
        for i in range(n + 1):
            if num[i] not in nums:
                return num[i]
