"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        l = []
        for i in intervals:
            l.append([i.start,i.end])

        l.sort(key = lambda x: x[0])
        mheap = []
        #conflict if i+1 start is lesser than i's end

        for i in range(0, len(l)):
            if len(mheap) > 0 and mheap[0] <= l[i][0]:
                heapq.heappop(mheap)
            heapq.heappush(mheap,l[i][1])
        
        return len(mheap)

                

            

