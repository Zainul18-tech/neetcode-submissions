class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        total = 0
        target = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                total += 1
                target = max(total,target)
            else:
                total = 0

        return target        