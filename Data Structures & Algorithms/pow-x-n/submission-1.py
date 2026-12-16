class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0: return 1
        if n % 2 == 0:
            return self.myPow(x, n/2)**2
        else:
            if n < 0: return self.myPow(x,n+1) / x
            else: return self.myPow(x,n-1) * x
        
        