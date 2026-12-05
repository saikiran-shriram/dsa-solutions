class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)
        while left < right :
            curr_wt = 0
            days_count = 1
            mid = (left + right) //2
            for i in range(len(weights)) : 
                curr_wt += weights[i]
                if curr_wt > mid :
                    days_count += 1
                    curr_wt -= weights[i]
                    curr_wt = weights[i]
            if days_count <= days :
                right = mid 
            else :
                left = mid +1
        return left
        