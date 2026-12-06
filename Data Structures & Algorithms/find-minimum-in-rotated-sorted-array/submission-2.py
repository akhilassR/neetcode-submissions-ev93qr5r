class Solution:
    def findMin(self, nums: List[int]) -> int:
        # unsorted half contains min

        l, r = 0, len(nums) -1
        minimum = nums[0]
        while l <= r:

            if nums[r] > nums[l]: #sorted
                minimum = min(minimum, nums[l])
                break

            mid = (l+r)//2
            minimum = min(minimum, nums[mid])

            if nums[mid] >= nums[l]: #left sorted, min is in unsorted
                l = mid + 1
            else:
                r = mid - 1
            
        return minimum
