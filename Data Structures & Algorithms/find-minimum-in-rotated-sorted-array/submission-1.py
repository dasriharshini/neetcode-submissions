class Solution:
    def findMin(self, nums: List[int]) -> int:
        l=0
        r=len(nums)-1
        minimum = nums[0]

        while (l<=r):
            mid = (l+r)//2
            

            if nums[l]<=nums[mid]:
                minimum = min(minimum,nums[l])
                l=mid+1
            else:
                minimum = min(minimum,nums[mid])
                r=mid-1
        return minimum

        
        