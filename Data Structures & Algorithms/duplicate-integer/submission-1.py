class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash = set()
        f = False
        
        for _ in nums:
            f |= _ in hash
            hash.add(_)
        
        
        return f
        