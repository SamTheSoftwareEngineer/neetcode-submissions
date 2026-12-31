class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        x = min(nums)
        n = len(nums)
        nums = sorted(nums)
        
        if n == 1:
            return True

        if list(range(x, x + n)) == nums:
            return True
        else:
            return False
            
        