class Solution(object):
    def toggleLightBulbs(self, bulbs):
        s = set()

        for x in bulbs:
            if x in s:
                s.remove(x)
            else:
                s.add(x)

        return sorted(s)