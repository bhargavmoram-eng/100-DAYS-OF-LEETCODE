class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        # pre[v] stores a bitmask of all nodes u that must come before v
        pre = [0] * n
        for u, v in edges:
            pre[v] |= (1 << u)
        
        total_states = 1 << n
        dp = [-1] * total_states
        dp[0] = 0
        
        for mask in range(total_states):
            if dp[mask] == -1:
                continue
            
            # 1-based position for the next node to be added
            pos = bin(mask).count('1') + 1
            
            for v in range(n):
                # Check if node v is not yet processed and all its prerequisites are met
                if not (mask & (1 << v)) and (mask & pre[v]) == pre[v]:
                    next_mask = mask | (1 << v)
                    new_profit = dp[mask] + pos * score[v]
                    if new_profit > dp[next_mask]:
                        dp[next_mask] = new_profit
                        
        return dp[total_states - 1]
