#valid anagram
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        f=[0]*26
        for ch in s:
            f[ord(ch)-97]+=1
        for ch in t:
            f[ord(ch)-97]-=1
        for i in f:
            if i!=0:
                return False
        return True                