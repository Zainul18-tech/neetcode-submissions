class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        i = 0

        for j in range(len(nums)):
            if nums[i]:
                nums[i] , nums[j] = nums[j] , nums[i]
                j += 1   