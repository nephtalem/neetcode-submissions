class Solution:
    def minStoneSum(self, piles: List[int], k: int) -> int:
        neg_piles = [-x for x in piles]
        heapq.heapify(neg_piles)
        
        for i in range(k):
            popped = heapq.heappop(neg_piles)
            insert = popped//2
            heapq.heappush(neg_piles, insert)

        total = sum(neg_piles)
        return -total
