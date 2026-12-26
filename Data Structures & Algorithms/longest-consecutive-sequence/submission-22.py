class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        nums = set(nums)
        for i in nums:
            if i-1 in nums:
                continue
            satisfied = 1
            while i + satisfied in nums:
                satisfied += 1
            if satisfied > longest:
                longest = satisfied
        return longest

            

            
            

        