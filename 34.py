class Solution(object):
    def finding(self,nums,x):
        low=0
        high=len(nums)-1
        while (low<=high):
            middle=low+(high-low)/2
            if (nums[middle]<x):
                low=middle+1
            else:
                high=middle-1
        return low

    def searchRange(self, nums, target):
        first=self.finding(nums,target)
        if (first==len(nums) or nums[first]!=target):
            return [-1,-1]
        last=self.finding(nums,target+1)-1
        return [first,last]       
        