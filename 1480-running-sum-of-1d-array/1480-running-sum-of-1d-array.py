class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        output = []
        for i in range(len(nums)):
            if len(output) == 0:
                output.append(nums[i])
            else:
                output.append(output[-1] + nums[i])
        return output