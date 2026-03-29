class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        f = False
        for _ in range(len(nums) - 1):
            f |= nums[_] == nums[_ + 1]
        return f
        