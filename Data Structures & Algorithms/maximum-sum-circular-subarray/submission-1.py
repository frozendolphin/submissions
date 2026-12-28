class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        gMax, gMin = nums[0], nums[0]
        curMax, curMin = 0, 0
        total = 0

        for n in nums:
            curMax = n + max(curMax, 0)
            curMin = n + min(curMin, 0)
            total += n

            gMax = max(gMax, curMax)
            gMin = min(gMin, curMin)
        
        return gMax if gMax < 0 else max(gMax, total - gMin)
                
