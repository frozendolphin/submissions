class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        curSum = 0
        count = 0
        L = 0

        for R in range(len(arr)):
            if R - L >= k: 
                curSum -= arr[L]
                L += 1
            curSum += arr[R]
            if R - L + 1 == k and curSum // k >= threshold:
                count += 1
        
        return count