class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        threshold *= k
        curSum = 0
        count = 0


        for R in range(len(arr)):
            curSum += arr[R]
            if R >= k - 1:
                count += curSum >= threshold
                curSum -= arr[R - k + 1]
        
        return count