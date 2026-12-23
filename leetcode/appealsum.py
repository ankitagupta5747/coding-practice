class Solution(object):
    def appealSum(self, s):
        last = {}
        ans = 0
        total = 0

        for i in range(len(s)):
            c = s[i]

            total += i - last.get(c, -1)
            ans += total

            last[c] = i

        return ans