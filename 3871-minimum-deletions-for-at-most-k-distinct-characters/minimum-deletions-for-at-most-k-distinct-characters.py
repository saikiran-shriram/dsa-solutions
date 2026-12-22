class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        for ch in s :
            if ch in freq :
                freq[ch] += 1
            else :
                freq[ch] = 1
        if len(freq.keys()) <= k :
            return 0 
        count = 0
        lst = sorted(freq, key=lambda ch: freq[ch])
        for i in range(len(lst)-k) :
            count += freq[lst[i]]
            del freq[lst[i]]
        return count