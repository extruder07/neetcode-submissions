class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash = {}
        for i in strs:
            if ''.join(sorted(i)) in hash:
                hash[''.join(sorted(i))].append(i)
            else:
                hash[''.join(sorted(i))] = [i]
        
        ans = []
        for a, b in hash.items():
            ans.append(b)
            print(a, b)

        return ans