class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        parent = list(range(n))
        
        def find(i):
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]
        
        result = []
        
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)
            
            if root_u == root_v:
                result.append(True)
                continue
            
            can_connect = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                
                # Check if merging u and v connects restricted pair x and y
                if (root_u == root_x and root_v == root_y) or (root_u == root_y and root_v == root_x):
                    can_connect = False
                    break
            
            if can_connect:
                parent[root_u] = root_v
                result.append(True)
            else:
                result.append(False)
                
        return result
