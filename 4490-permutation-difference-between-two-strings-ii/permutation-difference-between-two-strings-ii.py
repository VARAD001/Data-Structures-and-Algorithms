class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        indices = defaultdict(deque)
        for i, c in enumerate(s):
            indices[c].append(i)
        res = 0
        for j, c in enumerate(t):
            i = indices[c].popleft()
            res += abs(i-j)
        return res
