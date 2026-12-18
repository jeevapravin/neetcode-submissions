class Solution:
    def sortColors(self, nums: list[int]) -> None:
        # nums2 = [-1] * len(nums)
        # left = 0
        # right = len(nums) - 1

        # for num in nums:
        #     if num == 0:
        #         nums2[left] = 0
        #         left += 1
        #     elif num == 2:
        #         nums2[right] = 2
        #         right -= 1

        # for i in range(left, right + 1):
        #     nums2[i] = 1

        # nums[:] = nums2

        l, r = 0, len(nums)-1
        i = 0

        def swap(a,b) :
            tmp = nums[a]
            nums[a] = nums[b]
            nums[b] = tmp

        while i <= r :
            if nums[i] == 0 :
                swap(i,l)
                l += 1

            elif nums[i] == 2:
                swap(i,r)
                r -= 1
                i -= 1
            i += 1


