class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # res= 1
        # output = []

        # for i in range(len(nums)):
        #     res=1
        #     for j in range(len(nums)):
        #         if i == j:
        #             continue
        #         res = res * nums[j]
        #     output.append(res)
        
        # return output

        full = 1
        data =[]
        zero = 0

        for n in nums:
            if n != 0:
                full *= n
            else:
                zero += 1
        
        for i in range(len(nums)):
            if zero == 0:
                data.append(int(full / nums[i]))
            elif zero == 1 and nums[i] == 0:
                data.append(full)
            else:
                data.append(0)
        
        return data