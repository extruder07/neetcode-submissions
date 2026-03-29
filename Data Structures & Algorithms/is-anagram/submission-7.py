class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = {}

        for i in s: 
            if i not in a: a[i] = 1
            else: a[i] += 1
        for i in t: 
            if i not in a: a[i] = 1
            else: a[i] -= 1

        for key in a:
            if a[key] != 0: return False
        
        return True