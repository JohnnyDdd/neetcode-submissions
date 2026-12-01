class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        l, r = newInterval[0], newInterval[1]
        ret = []
        cnt = 0
        while cnt < len(intervals) and intervals[cnt][1] < l:
            if intervals[cnt][1] < l:
                ret.append(intervals[cnt])
                cnt += 1
        
        if cnt == len(intervals): 
            ret.append(newInterval)
            return ret

        insert = [l,r]
        for i in range(cnt, len(intervals)):
            li, ri = intervals[i][0], intervals[i][1]
            if li > insert[1] : break
            
            elif li in range(insert[0], insert[1]+1):
                if ri > insert[1]: 
                    insert[1] = ri

            elif li < insert[0]:
                insert[0] = li
                if ri > insert[1]:
                    insert[1] = ri
            cnt += 1
              
        ret.append(insert)
        for j in range(cnt, len(intervals)):
            ret.append(intervals[j])
        return ret