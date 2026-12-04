class Solution:
    def firstMatchingIndex(self, s: str) -> int:   # rename to match the starter code
        n = len(s)
        for i in range((n + 1) // 2):
            if s[i] == s[n - 1 - i]:
                return i
        return -1