class Solution(object):
    def possiblyEquals(self, s1, s2):
        n = len(s1)
        m = len(s2)
        memo = {}

        def dfs(i, j, diff):
            if (i, j, diff) in memo:
                return memo[(i, j, diff)]

            if i == n and j == m:
                return diff == 0

            ans = False

            if i < n and s1[i].isdigit():
                num = 0
                while i < n and s1[i].isdigit():
                    num = num * 10 + int(s1[i])
                    i += 1
                    if dfs(i, j, diff + num):
                        ans = True
                        break

            if not ans and j < m and s2[j].isdigit():
                num = 0
                while j < m and s2[j].isdigit():
                    num = num * 10 + int(s2[j])
                    j += 1
                    if dfs(i, j, diff - num):
                        ans = True
                        break

            if not ans and diff > 0 and j < m and s2[j].isalpha():
                ans = dfs(i, j + 1, diff - 1)

            if not ans and diff < 0 and i < n and s1[i].isalpha():
                ans = dfs(i + 1, j, diff + 1)

            if not ans and diff == 0 and i < n and j < m:
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j]:
                        ans = dfs(i + 1, j + 1, 0)

            memo[(i, j, diff)] = ans
            return ans

        return dfs(0, 0, 0)