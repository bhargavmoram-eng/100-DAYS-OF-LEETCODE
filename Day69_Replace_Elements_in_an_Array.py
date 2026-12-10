class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        # Map each distinct number to its current index
        pos = {num: i for i, num in enumerate(nums)}
        
        for old_val, new_val in operations:
            # Find the index of the number to replace in O(1) time
            idx = pos[old_val]
            
            # Update the array in-place
            nums[idx] = new_val
            
            # Update the hash map for future operations
            del pos[old_val]
            pos[new_val] = idx
            
        return nums
