class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        
        for char in s:
            if stack:
                diff = abs(ord(char) - ord(stack[-1]))
                # Consecutive in alphabet (diff == 1) or circular wrap-around 'a'/'z' (diff == 25)
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(char)
            
        return "".join(stack)
