class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums) #O(n)
     

        while len(nums) > k : #O(n-k)
            heapq.heappop(nums) #O(n-k(logn))
        
        return nums[0]