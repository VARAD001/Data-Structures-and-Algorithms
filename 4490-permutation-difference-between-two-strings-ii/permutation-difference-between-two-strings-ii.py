class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        indices = {}
        for i, c in enumerate(s):
            indices.setdefault(c, []).append(i)
        res = 0
        seen = {}
        for j, c in enumerate(t):
            k = seen.get(c, 0)
            res += abs(indices[c][k] - j)
            seen[c] = k + 1
        return res
