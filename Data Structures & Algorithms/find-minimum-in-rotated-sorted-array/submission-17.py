class Solution:
    def findMin(self, nums: List[int]) -> int:
        mid = len(nums)//2
        p1 = 0
        p2 = len(nums)-1
        result = nums[mid] 

        if nums[mid] >= nums[p1]: #search right
            p1 = mid+1
            while p1 <= p2:
                if nums[p1] < result:
                    result = nums[p1]
                p1+=1

        else:               #search left
            p2 = mid-1                    
            while p1 <= p2:
                if nums[p2] < result:
                    result = nums[p2]
                p2-=1
        if nums[0] < result:
            return nums[0]
        else:
            return result



        