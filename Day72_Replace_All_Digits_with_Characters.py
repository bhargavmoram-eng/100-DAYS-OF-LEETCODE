class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        chars = list(s)
        
        for i in range(1, len(chars), 2):
            # Shift the previous character forward by the current digit
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
            
        return "".join(chars)
