class Solution:
    def reverseBits(self, n: int) -> int:
        ret = 0
        for i in range(32):
            bit = ((1 << i) & n) >> i
            ret |= bit << (31-i) 
        return ret