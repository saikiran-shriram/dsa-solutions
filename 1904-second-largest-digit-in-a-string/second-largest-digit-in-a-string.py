class Solution:
    def secondHighest(self, s: str) -> int:
        new_s = list(map(int,filter(str.isdigit,s)))
        if not new_s  :
            return -1
        largest = new_s[0]
        second = -1
        for i in range(len(new_s)) :
            if new_s[i] > largest :
                second = largest
                largest = new_s[i]
            elif new_s[i] > second and largest != new_s[i] :
                second = new_s[i]
        return second
