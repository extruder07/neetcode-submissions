class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for _ in strs:
            s += _ + '.'
        
        return s

    def decode(self, s: str) -> List[str]:
        arr = s.split('.')
        arr.pop()
        return arr