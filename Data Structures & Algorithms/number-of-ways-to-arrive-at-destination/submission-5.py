class Solution:
    def countPaths(self, n: int, roads: List[List[int]]) -> int:
        graph = defaultdict(list)
        for src, dest, cost in roads:
            graph[src].append((dest, cost))
            graph[dest].append((src, cost))
        
        costs_to_node = [float('inf')] * n
        costs_to_node[0] = 0
        ways_to_node = [0] * n
        ways_to_node[0] = 1
        priority_queue = [(0, 0)] # Cost, Node, Parent

        while priority_queue:
            curr_cost, curr_node = heapq.heappop(priority_queue)
            if curr_cost > costs_to_node[n-1]:
                break

            for neighbor, cost in graph[curr_node]:
                new_cost = cost + curr_cost
                if costs_to_node[neighbor] == float('inf'):
                    costs_to_node[neighbor] = new_cost
                    ways_to_node[neighbor] = ways_to_node[curr_node]
                    heapq.heappush(priority_queue, (new_cost, neighbor))
                elif new_cost == costs_to_node[neighbor]:
                    ways_to_node[neighbor] += ways_to_node[curr_node]

        return ways_to_node[n-1] % (10 ** 9 + 7)