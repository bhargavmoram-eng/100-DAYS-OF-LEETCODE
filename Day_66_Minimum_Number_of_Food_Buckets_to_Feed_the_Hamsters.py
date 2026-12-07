class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        buckets = 0
        i = 0
        n = len(hamsters)
        
        while i < n:
            if hamsters[i] == 'H':
                # 1. Greedily try placing a bucket to the right (feeds i and potentially i + 2)
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 3  # Skip i + 1 (bucket) and i + 2 (already fed if 'H')
                # 2. Otherwise, try placing a bucket to the left
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                # 3. Trapped hamster: neither adjacent spot is empty
                else:
                    return -1
            else:
                i += 1
                
        return buckets
