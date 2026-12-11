#1720. Decode XORed Array
class Solution:
    def decode(self, encoded: list[int], first: int) -> list[int]:
        arr=[first]
        for i in range(1,len(encoded)+1):
            arr.append(encoded[i-1]^arr[-1])
        return arr   