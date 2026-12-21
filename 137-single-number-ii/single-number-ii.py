class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        freq = {}
        for i in range(len(nums)) :
            if nums[i] in freq :
                freq[nums[i]] += 1
            else :
                freq[nums[i]] = 0
        for key, value in freq.items() :
            if value == 0 :
                return key