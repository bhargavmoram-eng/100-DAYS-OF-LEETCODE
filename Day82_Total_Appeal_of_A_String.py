class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last_pos = {}
        total_appeal = 0
        n = len(s)
        
        for i, ch in enumerate(s):
            prev = last_pos.get(ch, -1)
            total_appeal += (i - prev) * (n - i)
            last_pos[ch] = i
            
        return total_appeal
