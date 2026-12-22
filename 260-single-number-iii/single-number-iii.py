class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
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