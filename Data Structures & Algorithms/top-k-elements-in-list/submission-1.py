class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = {}
        for num in nums:
            if num not in res:
                res[num] = 1
            else:
                res[num] += 1
        
        heap = []
        for num in res:
            heapq.heappush(heap, (res[num], num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        r = []
        for i in range(k):
            r.append(heapq.heappop(heap)[1])
        return r