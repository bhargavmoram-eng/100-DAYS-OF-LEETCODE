from collections import defaultdict

class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        # Map each old character to a set of valid new characters
        allowed = defaultdict(set)
        for old_char, new_char in mappings:
            allowed[old_char].add(new_char)
            
        n, m = len(s), len(sub)
        
        # Check every substring of s with length equal to sub
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in allowed[sub[j]]:
                    match = False
                    break
            if match:
                return True
                
        return False
