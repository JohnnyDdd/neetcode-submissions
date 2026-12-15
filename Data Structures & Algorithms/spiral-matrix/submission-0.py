class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        n, m = len(matrix), len(matrix[0])
        lm, rm = 0, m
        un, dn = 0, n

        while lm < rm and un < dn:
            #print(f"lm: {lm}; rm: {rm}; un: {un}; dn: {dn}")
            #right
            for i in range(lm, rm):
                res.append(matrix[un][i])
            un += 1
            #down
            if un == dn: break
            for j in range(un, dn):
                res.append(matrix[j][rm-1])
            rm -= 1
            #left
            if lm == rm: break
            for i in range(rm-1, lm-1, -1):
                res.append(matrix[dn-1][i])
            dn -= 1
            #up
            if un == dn: break
            for j in range(dn-1, un-1, -1):
                res.append(matrix[j][lm])
            lm += 1
        return res