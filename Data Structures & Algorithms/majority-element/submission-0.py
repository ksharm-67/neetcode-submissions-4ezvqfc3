class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq, tgt = Counter(nums), len(nums) // 2
        for k, v in freq.items():
            if v > tgt:
                return k