class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        largest_so_far = -1

        for i in range(len(arr) - 1, -1, -1):
            current_val = arr[i]
            arr[i] = largest_so_far
            largest_so_far = max(largest_so_far, current_val)
            
            
        return arr

