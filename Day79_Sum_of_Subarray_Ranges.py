class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        
        def sum_subarray_mins():
            res = 0
            stack = []
            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] >= nums[i]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    res += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return res

        def sum_subarray_maxs():
            res = 0
            stack = []
            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] <= nums[i]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    res += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return res

        return sum_subarray_maxs() - sum_subarray_mins()

        
