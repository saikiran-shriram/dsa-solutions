class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        updated = nums.copy()
        n= len(nums)
        step = 0
        while step < k :
            for i in range(n) :
                if i > 0 and nums[i] > nums[i-1] :
                    updated[i] += 1
                if i < n-1 and nums[i] <= nums[i+1] :
                    updated[i] -= 1
            nums = updated.copy()
            step += 1
        return updated
            
        