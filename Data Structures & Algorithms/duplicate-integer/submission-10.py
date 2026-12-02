class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # seen = []
        # for i in nums:
        #     if i in seen:
        #         return True
        #     seen.append(i)
        # return False

        list_as_set = set(nums)
        if len(list_as_set) == len(nums):
            return False
        else:
            return True