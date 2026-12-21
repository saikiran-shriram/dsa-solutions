class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        freq = {}
        for i in range(len(nums)) :
            if nums[i] in freq :
                freq[nums[i]] += 1
            else :
                freq[nums[i]] = 0
        return [k for k,v in freq.items() if v == 0]