#Find the Target Object (Hot and Cold)
#Given an m x n char grid where 'o' is an empty cell and 'x' is the target object, find the target's position.
#You can't see the grid. Instead, you have an API getResponse(row, col) that tells you how your current guess
#compares to your PREVIOUS guess: HOTTER (closer to the target), COLDER (farther), SAME (same distance), or
#EXACT (you found it). It throws an error if row or col is out of bounds. You can guess any cell, in any order.
#There is always exactly one target. The 1st call always returns HOTTER (or EXACT if you hit the target).
#eg: [['o','o','o'],
#     ['o','o','o'],
#     ['x','o','o']] -> [2,0]

class Solution:
    def findTarget(self, m: int, n: int) -> list[int]:

        #Method 1 - Linear scan - TC O(m*n) calls, SC O(1)
        #call every cell until one says EXACT
        # for i in range(m):
        #     for j in range(n):
        #         if self.getResponse(i,j)==Response.EXACT:
        #             return [i,j]


        #Method 2 - Walk along row 0 to find the col, then down that col to find the row - TC O(m+n) calls, SC O(1)
        #moving 1 cell changes distance by exactly 1 (never SAME) -> keep moving while HOTTER,
        #first COLDER means the previous cell was the closest -> that's the target col (then row)
        # if self.getResponse(0,0)==Response.EXACT: return [0,0]
        # c=1 #c = the col we're guessing now
        # while c<=n-1: #walk right along row 0, stay inside the grid
        #     res=self.getResponse(0,c)
        #     if res==Response.EXACT: return [0,c]
        #     if res==Response.COLDER: break #got farther -> c-1 was the target col
        #     c+=1
        # col=c-1 #stopped on COLDER (or ran off the end) -> previous col was the closest
        # if self.getResponse(0,col)==Response.EXACT: return [0,col] #go back to (0,col), response compared to last guess -> ignore
        # r=1 #r = the row we're guessing now
        # while r<=m-1: #walk down col, stay inside the grid
        #     res=self.getResponse(r,col)
        #     if res==Response.EXACT: return [r,col]
        #     if res==Response.COLDER: break #got farther -> r-1 was the target row
        #     r+=1
        # return [r-1,col]


        #Method 3 - Binary search on row (save-answer), then on col (exact-match) - TC O(log m + log n) = O(log(m*n)) calls, SC O(1)
        #distance splits into a row part and a col part -> two guesses in the SAME column only differ in row,
        #so hotter/colder tells us which row is closer. Find the row first, then fix it and do the same for col
        #compare NEIGHBORS mid and mid+1 (like Find Peak Element): HOTTER -> mid+1 side, COLDER -> mid side
        #2 calls per step: guess mid (response vs previous guess -> ignore unless EXACT), then mid+1 (compares to mid)
        #(flattening the grid to 1D does NOT work: closer in 2D != same side in 1D, eg rows wrap around)

        #step 1: row search, col fixed at 0 -> the right row won't say EXACT (unless target is in col 0),
        #so save the best row as we go=> CLOSES BIN SEARCH TYPE -> CEILING BIN SEARCH
        lo,hi=0,m-1
        row=m-1 #if every step says HOTTER, target is in the last row
        while lo<=hi:
            mid=lo+(hi-lo)//2
            if self.getResponse(mid,0)==Response.EXACT: return [mid,0]
            if mid+1<m and self.getResponse(mid+1,0) in (Response.HOTTER,Response.EXACT): #mid+1 closer -> target row is mid+1 or later
                lo=mid+1
            else: #mid is closer (or no mid+1) -> target row is mid or earlier, save it
                row=mid
                hi=mid-1

        #step 2: col search on the target row -> the right col WILL say EXACT, so find it at mid
        lo,hi=0,n-1
        while lo<=hi:
            mid=lo+(hi-lo)//2
            if self.getResponse(row,mid)==Response.EXACT: #found it at mid
                return [row,mid]
            if mid+1<n and self.getResponse(row,mid+1) in (Response.HOTTER,Response.EXACT): #mid+1 closer -> target right of mid
                lo=mid+1 #EXACT at mid+1 counts as "go right" so it's never thrown away
            else: #mid closer (or no mid+1) -> target left of mid (not mid itself, it wasn't EXACT)
                hi=mid-1
        return [-1,-1] #unreachable: there's always exactly one target
