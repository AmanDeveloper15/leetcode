class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        prefix_end = [-1] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1
            if j < m:
                prefix_end[i + 1] = j
                j += 1
            else:
                prefix_end[i + 1] = -1

       
        suffix_start = [-1] * (n + 1)
        suffix_start[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            if j >= 0:
                suffix_start[i] = j
                j -= 1
            else:
                suffix_start[i] = -1

        
        for i in range(n):
            prev = prefix_end[i]
            nxt = suffix_start[i + 1]

            if i > 0 and prev == -1:   
                continue
            if nxt == -1:              
                continue
            if nxt - prev >= 2:        
                return True

        return False