from collections import defaultdict

class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        n = len(s)
        parent = list(range(n))
        
        def find(i):
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]
            
        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j
                
        # 1. Build connected components
        for u, v in pairs:
            union(u, v)
            
        # 2. Group indices by their root parent
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)
            
        # 3. Sort characters within each component and rebuild string
        res = list(s)
        for indices in components.values():
            chars = sorted(res[i] for i in indices)
            for idx, char in zip(sorted(indices), chars):
                res[idx] = char
                
        return "".join(res)
