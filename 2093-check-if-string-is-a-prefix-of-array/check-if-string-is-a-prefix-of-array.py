class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        st = ''
        for ch in words :
            st += ch
            if st == s :
                return True
        return False
        