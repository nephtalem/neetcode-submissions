class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # data = defaultdict(int)
        # for num in nums:
        #     data[num] += 1
        
        # print(data)
        counter = Counter(nums)
        heap = [
          (-count, num)  for num , count in counter.items()
        ]

        heapq.heapify(heap)

        return [heapq.heappop(heap)[1] for i in range(k)]
