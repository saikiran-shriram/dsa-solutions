class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        freq = {}
        for i in range(len(nums)) :
            if nums[i] in freq :
                freq[nums[i]] += 1
            else :
                freq[nums[i]] = 0
        return [k for k,v in freq.items() if v == 0]
        xor = 0
        for num in nums:
            xor = xor ^ num
        rightmost = xor & -xor
        a = 0
        b = 0
        for num in nums :
            if num & rightmost:
                a ^= num
            else :
                b ^= num
        return [a,b]