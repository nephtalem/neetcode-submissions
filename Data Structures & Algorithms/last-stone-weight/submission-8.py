class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        neg_stones = [-x for  x in stones]
        print(neg_stones)
        heapq.heapify(neg_stones)
        print(neg_stones)

        while len(neg_stones) > 1:
            popped1 = heapq.heappop(neg_stones)
            popped2 = heapq.heappop(neg_stones)
            result = -popped1 -  (-popped2)
            print(neg_stones)
            if popped1 < popped2:
                heapq.heappush(neg_stones, -result)

        if len(neg_stones) == 0:
            return 0
        
        return -neg_stones[0]
            
    