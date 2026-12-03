class Solution:
    def countBits(self, n: int) -> List[int]:
        ret = []
        for i in range(n+1):
            val = 0
            for j in range(32):
                if i & (1 << j): val += 1
            ret.append(val)
        return ret
        