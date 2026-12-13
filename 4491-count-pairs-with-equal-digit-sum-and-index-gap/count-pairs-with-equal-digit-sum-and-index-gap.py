class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        count = 0
        freq = {}
        def fun(j) :
            total = 0
            while j >0 :
                total += j%10
                j //= 10
            return total
        sums = [fun(x) for x in nums]
        for i in range(len(nums)) :
            if i >= d:
                freq[sums[i-d]] = freq.get(sums[i-d], 0) + 1
                count += freq.get(sums[i],0)
        return count

         