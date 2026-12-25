class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        scount = {}
        tcount = {}

        for letter in s:
            scount[letter] = scount.get(letter,0) + 1

        for letter in t:
            tcount[letter] = tcount.get(letter,0) + 1

        if scount == tcount:
            return True
        return False