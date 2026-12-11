class Solution(object):
    def canMakeSubsequence(self, s, t):
        a = 0
        b = 0

        for ch in t:
            if b < len(s) and s[b] == ch:
                b += 1

            b = max(b, a + 1)

            if a < len(s) and s[a] == ch:
                a += 1

        return b >= len(s)