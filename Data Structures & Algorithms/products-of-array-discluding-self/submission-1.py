class Solution:
    def productExceptSelf(self, arr: List[int]) -> List[int]:
        ans = []
        n = len(arr)
        # l = [0] * n
        r = [0] * n
        # l[0] = 1
        r[-1] = 1
        
        # for i in range(1, len(arr)):
        #     l[i] = l[i - 1] * arr[i - 1]
        
        # print(l)
        
        for i in range(len(arr) - 2, -1, -1):
            r[i] = r[i + 1] * arr[i + 1]
        
        print(r)

        l = 1
        for i in range(len(arr)):
            ans.append(l * r[i])
            l = l * arr[i]
        
        
        return ans
