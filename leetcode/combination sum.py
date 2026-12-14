class Solution(object):
    def combinationSum(self, candidates, target):
        result = []

        def solve(start, path, total):
            if total == target:
                result.append(path[:])
                return

            if total > target:
                return

            for i in range(start, len(candidates)):
                path.append(candidates[i])

                solve(i, path, total + candidates[i])

                path.pop()

        solve(0, [], 0)

        return result