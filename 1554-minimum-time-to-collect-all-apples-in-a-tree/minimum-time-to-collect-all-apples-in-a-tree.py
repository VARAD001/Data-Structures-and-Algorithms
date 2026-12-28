class Solution:
    def minTime(self, n: int, edges: list[list[int]], hasApple: list[bool]) -> int:
        if not edges:
            return 0
        res = 0
        parent = {0:None}
        q = deque(edges)
        while q:
            i = q.popleft()
            if i[0] in parent:
                parent[i[1]] = i[0]
            elif i[1] in parent:
                parent[i[0]] = i[1]
            else:
                q.append(i)
            
        seen = set([0])
        for i in range(len(hasApple)):
            if hasApple[i]:
                node = i
                while node not in seen:
                    # print(node)
                    res += 1
                    seen.add(node)
                    node = parent[node]
        return 2*res

        