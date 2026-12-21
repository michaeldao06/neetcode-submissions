class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        frequency = {}
        longest = 0
        p1 = 0
        max_freq = 0

        for p2 in range(len(s)):
            frequency[s[p2]] = frequency.get(s[p2], 0) + 1
            max_freq = max(max_freq, frequency[s[p2]])

            while (p2 - p1 + 1) - max_freq > k:
                frequency[s[p1]] -= 1
                p1 += 1

            longest = max(longest, p2 - p1 + 1)

        return longest