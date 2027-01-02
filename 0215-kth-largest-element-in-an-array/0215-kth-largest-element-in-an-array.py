class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = [-x for x in nums]
        heapq.heapify(heap)

        for num in range(0, k):
            res = -heappop(heap)
        
        return res