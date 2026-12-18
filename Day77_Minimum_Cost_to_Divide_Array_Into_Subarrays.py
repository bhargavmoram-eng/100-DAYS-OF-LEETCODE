class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        
        # Build 1-indexed prefix sum arrays
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        # dp[i] = min cost to partition suffix nums[i:]
        dp = [float('inf')] * (n + 1)
        dp[n] = 0
        
        for i in range(n - 1, -1, -1):
            # Penalty for starting a new subarray at index i applies to all remaining costs
            suffix_penalty = k * (pref_cost[n] - pref_cost[i])
            
            for j in range(i, n):
                subarray_cost = pref_nums[j + 1] * (pref_cost[j + 1] - pref_cost[i])
                total = subarray_cost + suffix_penalty + dp[j + 1]
                if total < dp[i]:
                    dp[i] = total
                    
        return dp[0]
