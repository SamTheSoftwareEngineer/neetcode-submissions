class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0 
        
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
            
        


"""
    Loop through the nums array and if nums[i] = val, set nums[i] = _
    nums[i] = nums[i + 1]
    nums[i+ 1] = _


    [3, 2, 2, 3] val = 3

    [_, 2, 2, _]  --> [2, 2, _ , _]

    """ 