class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        satisfied = 1
        needed = {}
        longest = 0
        if nums == []:
            return 0
        nums = sorted(set(nums))
        for i in range(len(nums)):
            needed[nums[i]+1] = nums[i]
            if nums[i] in needed or nums[i]+1 in needed.values():
                satisfied += 1
            if nums[i] != nums[i-1] + 1:
                if satisfied > longest:
                    longest = satisfied
                satisfied = 1
                print(longest)
        if satisfied > longest:
            longest = satisfied
        print(nums)
        return longest

            
            

        