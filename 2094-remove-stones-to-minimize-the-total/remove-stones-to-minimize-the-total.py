class Solution:
    def minStoneSum(self, piles: list[int], k: int) -> int:
        import heapq
        heap = [-x for x in piles]
        heapq.heapify(heap)
        while k > 0 :
            largest = -heapq.heappop(heap)
            remaining = largest - (largest // 2)
            heapq.heappush(heap, -remaining)
            k -= 1
        return -sum(heap)