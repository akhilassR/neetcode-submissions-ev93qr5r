class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [0] * n
        before = [0] * n
        after = [0] * n

        before[0] = 1
        after[n-1] = 1
        #before/suffix array build
        for i in range(1, n):
            before[i] = nums[i-1] * before[i-1]

        for i in range(n-2, -1, -1):
            after[i] = nums[i+1] * after[i+1]
        
        for i in range(n):
            output[i] = before[i] * after[i]
        
        return output
