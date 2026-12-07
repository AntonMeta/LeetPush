class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        deg = defaultdict(int) 
        for u, v in pairs:
            graph[u].append(v)
            deg[u] += 1
            deg[v] -= 1

        start = next((x for x in deg if deg[x] == 1), pairs[0][0])

        path, stack = [], [start]
        while stack:
            while graph[stack[-1]]:
                stack.append(graph[stack[-1]].pop())
            path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]