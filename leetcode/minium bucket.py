class Solution:
    def minimumBuckets(self, hamsters):
        n = len(hamsters)
        buckets = list(hamsters)
        count = 0

        for i in range(n):
            if buckets[i] == 'H':
                if i > 0 and buckets[i-1] == 'B':
                    continue

                if i < n-1 and buckets[i+1] == '.':
                    buckets[i+1] = 'B'
                    count += 1

                elif i > 0 and buckets[i-1] == '.':
                    buckets[i-1] = 'B'
                    count += 1

                else:
                    return -1

        return count 