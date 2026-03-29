class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash = {}
        for i in strs:
            cnt = [0] * 26
            for c in i:
                cnt[ord(c) - ord('a')] += 1
            if tuple(cnt) in hash:
                hash[tuple(cnt)].append(i)
            else:
                hash[tuple(cnt)] = [i]
        
        ans = []
        for a, b in hash.items():
            ans.append(b)
            print(a, b)

        return ans