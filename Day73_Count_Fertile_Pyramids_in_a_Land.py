class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        def count_regular(g):
            m, n = len(g), len(g[0])
            # Copy the grid to store max pyramid heights with apex at (r, c)
            dp = [row[:] for row in g]
            total = 0
            
            # Iterate bottom-up from the second-to-last row
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )
                        # Heights >= 2 are valid pyramids
                        total += dp[r][c] - 1
                        
            return total

        # Sum regular pyramids + inverse pyramids (regular pyramids on flipped grid)
        return count_regular(grid) + count_regular(grid[::-1])
