class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        count = 0
        for i in range(len(arr)) :
            freq[arr[i]] = freq.get(arr[i],0) + 1
        for key , value in freq.items() :
            if value == 1 :
                count += 1
            if count == k :
                return key
        return ""
            