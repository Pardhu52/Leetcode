class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        fre=sorted(Counter(s).values())
        dele=0
        while len(fre)>k:
            dele+=fre.pop(0)
        return dele
        