class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        iterator = abs(x)
        while iterator:
            digit = iterator % 10
            if (res * 10 + digit) > 0x7FFFFFFF: 
                return 0
            res = res * 10 + digit
            iterator //= 10
        return res if x >= 0 else -res