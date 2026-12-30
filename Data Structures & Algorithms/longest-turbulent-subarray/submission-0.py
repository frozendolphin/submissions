class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        L, res, prev = 0, 1, 0

        for R in range(1, len(arr)):
            cur = (arr[R] > arr[R - 1]) - (arr[R] < arr[R - 1])
            
            if cur == 0:
                L = R
            elif cur == prev:
                L = R - 1
            
            res = max(res, R - L + 1)
            prev = cur
        
        return res