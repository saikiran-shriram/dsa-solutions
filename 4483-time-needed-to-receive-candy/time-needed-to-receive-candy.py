class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        numChildren += 1
        count = 0
        while numChildren > 0 or numAdults > 0:
            children_served = min(numChildren , 8)
            adults_served = min(numAdults , 4)
            children_share = 8 - children_served
            adults_share = 4 - adults_served
            numChildren -= children_served 
            extra_child = min(numChildren, adults_share) 
            numChildren -= extra_child
            numAdults -= adults_served
            extra_adult = min(numAdults, children_share)
            numAdults -= extra_adult
            if numChildren  == 0:
                return count 
            count += 5
        return count
            
        