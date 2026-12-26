class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        longest = 0
        p1 = 0

        for p2 in range(len(s)):
            while s[p2] in window:
                window.remove(s[p1])
                p1 += 1
                longest = max(p2-p1+1, longest)
            window.add(s[p2])

        return max(longest, len(window))
        
        