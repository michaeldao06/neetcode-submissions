class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        used = []
        freq = {}
        for i in t:
            freq[i] = freq.get(i,0) + 1
        window = {}
        needed = len(freq)
        satisfied = 0
        p1 = 0
        if len(s) != len(t):
            return False
        for p2 in range(len(s)):
            if s[p2] not in freq:
                return False
            window[s[p2]] = window.get(s[p2],0)+1
            if window[s[p2]] == freq[s[p2]]:
                satisfied += 1
        if satisfied == needed:
            return True
        else:
            return False

            
            


        