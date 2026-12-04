class Solution:
    def getSum(self, a: int, b: int) -> int:
        ret = 0
        carry_in, carry_out = 0,0
        for i in range(32):
            mapped_a, mapped_b = (a >> i) & 1, (b >> i) & 1
            sum_bit = mapped_a ^ mapped_b ^ carry_in
            if sum_bit: ret |= 1 << i
            if mapped_a & mapped_b: carry_out = 1
            else:
                if mapped_a & carry_in or mapped_b & carry_in: carry_out = 1
                else: carry_out = 0
            carry_in = carry_out

        sign = ret & (1 << 31)
        if sign:    
            ret = ~(ret^((2**32)-1))
        return ret

sol = Solution()
print(sol.getSum(12,-13))
