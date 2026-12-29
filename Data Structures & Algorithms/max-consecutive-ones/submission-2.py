class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        ans = 0
        final_ans = 0 

        for i in range(len(nums)):
            if nums[i] == 1:
                ans += 1
                if ans > final_ans:
                    final_ans = ans
            else:
                ans = 0
            
            
        return final_ans

        # Time complexity: O(n), Space = O(1)
        
