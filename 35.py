class Solution(object):
    def searchInsert(self, nums, target):
        low=0
        high=len(nums)-1
        while (low<=high):
            middle=low+(high-low)/2
            if nums[middle]==target:
                return middle
            elif nums[middle]<target:
                low=middle+1
            else:
                high=middle-1
        return low
        