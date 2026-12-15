class Solution:
    def isHappy(self, n: int) -> bool:
        visited = set()
        digits = [int(d) for d in str(n)]
        det = 0
        while det != 1:
            det = 0
            for i in digits: det += i**2
            if det in visited: return False
            visited.add(det)
            digits = [int(d) for d in str(det)] 
        return True