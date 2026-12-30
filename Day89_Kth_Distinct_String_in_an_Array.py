from collections import Counter

class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        # Step 1: Count the frequency of each string in the array
        counts = Counter(arr)
        
        # Step 2: Iterate through the original array to preserve order
        for s in arr:
            if counts[s] == 1:
                k -= 1
                # Step 3: Return when we hit the kth distinct string
                if k == 0:
                    return s
                    
        return ""
