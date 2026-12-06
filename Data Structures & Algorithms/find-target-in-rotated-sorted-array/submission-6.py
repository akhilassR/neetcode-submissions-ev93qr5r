class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) -1

        while l <= r:
            m = (l+r) // 2
            if target == nums[m]:
                return m
            # [4 5 6 7 1 2 3]
            if nums[m] >= nums[l]: #in sorted left half
                if target < nums[l] or target > nums[m]:
                    l = m + 1
                else:
                    r = m - 1
            else: #in sorted right half
                if target > nums[r] or target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
        return -1