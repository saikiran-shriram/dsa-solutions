from collections import Counter
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq = Counter(x for pair in edges for x in pair)
        for val,freq in freq.items() :
            if freq == len(edges) :
                return val
