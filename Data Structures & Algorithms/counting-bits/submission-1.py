class Solution:
    def countBits(self, n: int) -> List[int]:
        offset = 1
        ret = [0]*(n+1)
        for i in range(1,n+1):
            if i == 2*offset: 
                offset = i
            ret[i] = ret[i-offset]+1
        return ret
        