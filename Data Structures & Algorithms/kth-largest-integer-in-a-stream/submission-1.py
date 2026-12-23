import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.minHeap = nums
        heapq.heapify(self.minHeap)

        while(len(self.minHeap) > k):
            heapq.heappop(self.minHeap)

        print(self.minHeap)
    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val)
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        return self.minHeap[len(self.minHeap) - self.k]
        # self.nums.append(val)
        # self.nums.sort(reverse=True)
        # return self.nums[self.k-1]
