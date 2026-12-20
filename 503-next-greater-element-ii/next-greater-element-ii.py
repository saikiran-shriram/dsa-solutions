class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        result = []
        n = len(nums)
        for i in range(n) :
            for j in range(1, n):
                idx = (i + j) % n
                if nums[idx] > nums[i] :
                    result.append(nums[idx])
                    break
            else:
                result.append(-1)
        return result 