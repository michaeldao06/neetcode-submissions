class Solution:
    def findMin(self, nums: List[int]) -> int:
        p1 = 0
        while nums[p1] > nums[p1-1]:
            p1+= 1
            if p1 == len(nums)-1 and nums[p1] > nums[p1-1]:
                return nums[0]
        
        return nums[p1]
            
            
        
        