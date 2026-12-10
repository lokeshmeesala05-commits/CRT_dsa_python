#word pattern
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        d={}
        k=0
        words=[]
        words=s.split()

        #base case
        if len(pattern)!=len(words):
            return False

        for i in range(len(pattern)):
            l=pattern[i]
            w=words[i]
            if l in d:
                if d[l]!=w:
                    return False

            else:
                if w in d.values():
                    return False
                d[l]=w

        return True    