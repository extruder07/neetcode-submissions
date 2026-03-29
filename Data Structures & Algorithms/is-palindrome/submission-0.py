class Solution:
    def is_alphan(self, c):
        return (ord(c) - ord('A') >= 0 and ord('Z') - ord(c) >= 0) or (ord(c) - ord('a') >= 0 and ord('z') - ord(c) >= 0) or (ord(c) - ord('0') >= 0 and ord('9') - ord(c) >= 0)

    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        i = 0
        j = len(s) - 1

        while i < j:
            if not self.is_alphan(s[i]):
                i += 1
            elif not self.is_alphan(s[j]):
                j -= 1
            elif s[i] != s[j]:
                return False
            else:
                i += 1
                j -= 1
        

        return True
