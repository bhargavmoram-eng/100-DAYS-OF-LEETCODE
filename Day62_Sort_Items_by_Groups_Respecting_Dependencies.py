from collections import defaultdict, deque


class Solution(object):

    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        # 1. Assign unique group IDs to ungrouped items (-1)
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # 2. Build graphs and in-degree arrays for both items and groups
        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(list)
        group_indegree = [0] * group_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                # Item dependency
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                # Group dependency (only if they belong to different groups)
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper function for Kahn's Algorithm (Topological Sort)
        def topological_sort(graph, indegree, total_nodes):
            queue = deque([i for i in range(total_nodes) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            return order if len(order) == total_nodes else []

        # 3. Sort items and groups independently
        item_order = topological_sort(item_graph, item_indegree, n)
        group_order = topological_sort(group_graph, group_indegree, group_id)

        if not item_order or not group_order:
            return []

        # 4. Bucket sorted items by their group
        ordered_groups = defaultdict(list)
        for item in item_order:
            ordered_groups[group[item]].append(item)

        # 5. Flatten the buckets following the sorted group order
        result = []
        for grp in group_order:
            result.extend(ordered_groups[grp])

        return result
