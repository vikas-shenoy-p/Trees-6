#Sparse Search
#Given a sorted array of strings that is interspersed with empty strings, find the index of a given string.
#Return -1 if it isn't there.
#eg: ["at","","","","ball","","","car","","","dad","",""], s="ball" -> 4
#    same array, s="ballcar" -> -1

class Solution:
    def sparseSearch(self, strings: list[str], s: str) -> int:
        if s=="": return -1 #searching for a blank makes no sense, blanks are just filler

        #Method 1 - Linear scan - TC O(n), SC O(1)
        #ignores the sorting completely
        # for i in range(len(strings)):
        #     if strings[i]==s:
        #         return i
        # return -1


        #Method 2 - Binary search (exact-match style), if mid is blank expand outward to the nearest non-blank - SC O(1)
        #TC O(log n) when blanks are few, O(n) worst case when mostly blanks (eg ["","",...,"","x"])
        #sparse = MOSTLY blanks, so the worst case is realistic. Can't do better: blanks have to be looked at
        #exact-match: we can recognize the answer (strings[mid]==s), so if mid isn't it, drop it -> mid+1 / mid-1
        low,high=0,len(strings)-1
        while low<=high:
            mid=low+(high-low)//2

            if strings[mid]=="": #mid is blank -> can't compare with "", move to the nearest non-blank in [low,high]
                left,right=mid-1,mid+1
                while True:
                    if left<low and right>high: #BOTH out of range -> everything in [low,high] is blank -> doesnt exist in the row at all
                        return -1
                    if right<=high and strings[right]!="": #found a non-blank on the right
                        mid=right
                        break
                    if left>=low and strings[left]!="": #found a non-blank on the left
                        mid=left
                        break
                    left-=1 #only one side out of range -> keep expanding the other
                    right+=1

            #normal exact-match binary search on the non-blank at mid (lexicographic order)
            if strings[mid]==s: #found it
                return mid
            elif strings[mid]<s: #target is after mid
                low=mid+1 #moving from the NEW mid skips the blanks we already checked
            else: #target is before mid
                high=mid-1
        return -1
