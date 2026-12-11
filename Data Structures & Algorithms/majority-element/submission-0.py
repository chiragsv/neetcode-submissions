class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = {}
        majority = len(nums)//2
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        for key, value in freq.items():
            if value > majority:
                return key