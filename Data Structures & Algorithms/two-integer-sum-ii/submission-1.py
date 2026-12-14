class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # previous solution
        # data ={}
        # for i in range(len(numbers)):
        #     if (target - numbers[i]) in data:
        #         return [data[target - numbers[i]]+1, i+1]
        #     data[numbers[i]] = i

        # using two pointer
        l = 0
        r = len(numbers) -1

        while l < r:
            if numbers[l] + numbers[r] ==  target:
                return [l+1, r+1]
            elif numbers[l] + numbers[r] >= target:
                r -= 1
            else:
                l +=1

