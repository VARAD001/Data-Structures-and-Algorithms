class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        indices_s = defaultdict(list)
        indices_t = defaultdict(list)
        res = 0
        for i in range(len(s)):
            indices_s[s[i]].append(i)
        for i in range(len(t)):
            indices_t[t[i]].append(i)
        for char, ixes in indices_s.items():
            for j in range(len(indices_t[char])):
                res += abs(ixes[j]- indices_t[char][j])
            
        return res