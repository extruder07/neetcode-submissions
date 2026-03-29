class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1 = [0] * 26
        t1 = [0] * 26

        for _ in s: s1[ord(_) - ord('a')] += 1
        for _ in t: t1[ord(_) - ord('a')] += 1

        return s1 == t1