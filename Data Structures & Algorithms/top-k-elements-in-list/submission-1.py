class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i,0) + 1
        top = []
        for i in range(k):
            top.append(max(freq, key=freq.get))
            freq.pop(max(freq, key=freq.get))

        return top
        