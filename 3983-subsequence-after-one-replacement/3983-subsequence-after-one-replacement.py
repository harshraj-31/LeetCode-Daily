class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pre[i] = index in t just after matching s[:i] greedily from the left
        pre = [0] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:                       # can't match further
                for k in range(i + 1, n + 1):
                    pre[k] = m + 1           # mark impossible
                break
            j += 1
            pre[i + 1] = j

        # suf[i] = latest start in t where s[i:] can still be matched
        suf = [m] * (n + 1)
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                for k in range(i, -1, -1):
                    suf[k] = -1              # mark impossible
                break
            suf[i] = j
            j -= 1

        if pre[n] <= m:                      # already a subsequence
            return True

        # try replacing s[i]: need a free slot between prefix and suffix
        for i in range(n):
            if pre[i] < suf[i + 1]:
                return True
        return False