class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        result = []
        for i in range(len(points)):
            d = points[i][0]**2 + points[i][1]**2
            result.append([d, points[i]])
        result.sort(key = lambda x: x[0])
        return [item[1] for item in result[:k]]