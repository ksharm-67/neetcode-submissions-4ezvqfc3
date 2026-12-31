class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res, mp = [], Counter(nums)
        freq = [(k, v) for k, v in mp.items()]
        freq.sort(reverse=True, key=lambda x: x[1])
        
        return [freq[i][0] for i in range(k)]