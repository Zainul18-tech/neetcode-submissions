class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        total = 0
        target = 0 

        for i in range(0,len(nums)):
            if nums[i] == 1:
                target += 1
                total = max(total , target)
            else:
                target = 0
        return total
        