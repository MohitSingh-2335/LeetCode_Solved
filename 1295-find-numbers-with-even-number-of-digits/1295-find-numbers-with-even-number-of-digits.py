class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        for i in range(len(nums)):
            num_str = str(nums[i])
            if len(num_str) % 2 == 0:
                count += 1
        return count