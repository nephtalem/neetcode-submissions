class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones) >= 1:
            self.build_heap(stones)
            if len(stones) == 1:
                print("only one left")
                print(stones)
                return stones[0]
            if len(stones) == 2:
                print("only two left")
                if stones[0] > stones[1]:
                    mashed = stones[0] - stones[1]
                    stones.pop(1)
                    stones.pop(0)
                    stones.append(mashed)
                else: 
                    return 0
          
           
            if len(stones) >= 3:
                print("stones are greater than 3")
                print(stones)
                if stones[1] > stones[2]:
                    largest = 1
                else:
                    largest = 2
                if stones[0] > stones[largest]:
                    mashed = stones[0] - stones[largest]
                    print(mashed)
                    stones.pop(0)
                    stones.pop(largest-1)
                    stones.insert(0, mashed)

                    
                    print(stones) 
                else:
                    stones.pop(0)
                    stones.pop(largest-1)
            # print(stones)
        if len(stones) == 0:
            return 0

        # return stones
    
    
    def build_heap(self, arr):
        n = len(arr)
        for i in range(n//2-1, -1, -1):
            self.max_heapify(arr, n, i)

    def max_heapify(self, arr, n, i):
        l = self.left(i)
        r = self.right(i)

        if l < n and arr[l] > arr[i]:
            largest = l
        else:
            largest = i
        if r < n and arr[r] > arr[largest]:
            largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            self.max_heapify(arr, n, largest)
        
    def left(self, i):
        return 2*i + 1
    def right(self, i):
        return 2*i + 2