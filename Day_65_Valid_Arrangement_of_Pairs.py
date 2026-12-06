from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)
        
        # 1. Build the graph and record degrees
        for u, v in pairs:
            graph[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1
            
        # 2. Identify the starting node
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break
                
        # 3. Hierholzer's Algorithm (Iterative DFS)
        path = []
        stack = [start_node]
        
        while stack:
            curr = stack[-1]
            if graph[curr]:
                next_node = graph[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
                
        # 4. Reconstruct pairs from the reversed node path
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]

        
