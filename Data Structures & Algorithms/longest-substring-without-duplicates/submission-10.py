class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        p1 = 0
        longest = 0
        window = {}
       

        for p2 in range(len(s)):
            if s[p2] in window:
                longest = max(len(window),longest)
                while s[p2] in window:
                    window.pop(s[p1])
                    p1 += 1
                
                
            window[s[p2]] = window.get(s[p2],0) + 1
            

        print(window)
        return max(len(window),longest)
            




        