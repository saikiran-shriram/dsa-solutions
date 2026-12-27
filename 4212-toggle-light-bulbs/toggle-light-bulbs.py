class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        result = []
        for i in range(len(bulbs)) :
            freq[bulbs[i]] = freq.get(bulbs[i],0) +1 
        for key,value in freq.items():
            if value == 1 or value % 2 != 0 :
                result.append(key)
        result.sort()
        return result
