class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        Map = defaultdict(int)
        for c in s:
            Map[c] = Map.get(c, 0) + 1
        for c in t:
            if c not in Map or Map[c] <= 0:
                return False
            else:
                Map[c] = Map.get(c) - 1
        return all(value == 0 for value in Map.values())
        