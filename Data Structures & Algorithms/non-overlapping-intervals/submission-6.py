class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:x[1] )
        prev_interval= intervals[0][1]
        count=0
        for i in range(1,len(intervals)):
            if intervals[i][0]<prev_interval:
                count+=1
            else:
                prev_interval= intervals[i][1]
        return count