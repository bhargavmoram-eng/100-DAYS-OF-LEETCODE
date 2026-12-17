class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: longest arithmetic subarray ending at index i
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        # right[i]: longest arithmetic subarray starting at index i
        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Case 1: No changes, or changing an endpoint (index 0 or n - 1)
        ans = max(max(left), right[1] + 1, left[n - 2] + 1)

        # Case 2: Changing a middle element at index i
        for i in range(1, n - 1):
            # Extend left or right side individually
            ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)

            # Bridge left and right sides if nums[i - 1] and nums[i + 1] have an integer midpoint
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 == 0:
                diff = gap // 2
                cur_len = 3  # Covers indices i - 1, i, i + 1
                if i - 1 > 0 and nums[i - 1] - nums[i - 2] == diff:
                    cur_len += left[i - 1] - 1
                if i + 1 < n - 1 and nums[i + 2] - nums[i + 1] == diff:
                    cur_len += right[i + 1] - 1
                ans = max(ans, cur_len)

        return ans
