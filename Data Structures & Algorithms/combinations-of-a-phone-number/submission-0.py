class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        map =  {'2':['a','b','c'], '3':['d','e','f'], '4':['g','h','i'], 
                '5':['j','k','l'], '6':['m','n','o'], '7':['p','q','r','s'],
                '8':['t','u','v'], '9':['w','x','y','z']}
        results = []
        if not digits: return results
        def backtracking(cur):
            if len(cur) == len(digits):
                results.append(cur)
                return
            nxt = digits[len(cur)]
            for l in map[nxt]:
                backtracking(cur+l)
        for l in map[digits[0]]:
            backtracking(l)
        return results