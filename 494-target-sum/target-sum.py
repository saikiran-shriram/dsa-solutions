class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        memo = {}
        def solve(index, current_sum):
            if index == len(nums):
                return 1 if current_sum == target else 0
            key = (index, current_sum)
            if key in memo:
                return memo[key]
            add_count = solve(index + 1, current_sum + nums[index])
            sub_count = solve(index + 1, current_sum - nums[index])
            memo[key] = add_count + sub_count
            return memo[key]
        return solve(0,0)
        