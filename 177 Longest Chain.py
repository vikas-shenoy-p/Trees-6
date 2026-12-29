class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        #Longest String Chain
        #wordA is a predecessor of wordB if inserting exactly one letter anywhere in wordA (keeping the order of the
        #other letters) makes wordB. A chain is word1 -> word2 -> ... where each is a predecessor of the next.
        #Return the length of the longest chain using words from the list. A single word is a chain of length 1
        #eg: ["a","b","ba","bca","bda","bdca"] -> 4 (a -> ba -> bda -> bdca)
        #adding a letter = 26*(L+1) options per word, removing one = only L options -> always go backwards (remove)
        #dp[word] = longest chain ENDING at word, NOT its length: chains only go through words in the list
        #eg ["ab","abc","abcd","abcdf"] -> dp["abcdf"]=4, not 5 ("a"/"b" aren't in the list)


        #Method 1 - Brute force recursion - TC O(n log n + n * L! * L) worst case, SC O(n + L)
        #from each word, keep removing one char; if the shorter word exists, recurse on it
        #no memo -> the same word gets recomputed every time it's reached (eg "ba" from both "bca" and "bda")
        #each level can branch into up to L predecessors, depth up to L -> up to L! paths per word, each slice O(L)
        #sorting isn't needed for recursion (it fetches what it needs), but going biggest first allows an early stop:
        #a chain ending at a word of length L has at most L words -> once res >= len(word), nothing left can beat it
        # words.sort(key=len,reverse=True) #biggest first
        # s=set(words) #O(1) lookup: does this shorter word exist?
        # def dfs(word): #longest chain ENDING at word, going down through predecessors
        #     best=1 #the word alone is a chain of length 1
        #     for i in range(len(word)):
        #         pred=word[:i]+word[i+1:] #remove char i
        #         if pred in s:
        #             best=max(best,1+dfs(pred))
        #     return best
        # res=0
        # for word in words:
        #     if res>=len(word): #remaining words are this length or shorter -> can't beat res
        #         break
        #     res=max(res,dfs(word))
        # return res


        #Method 2 - Top down (DFS + memo) - TC O(n log n + n * L^2), SC O(n * L)
        #same recursion, but memo[word] stores the answer the first time -> each word computed once
        #TC: n words (each once thanks to memo) x L removals x O(L) to slice + hash the new string
        #biggest first: the first dfs calls go deep and fill the memo for most shorter words in one go
        # words.sort(key=len,reverse=True) #biggest first
        # s=set(words)
        # memo={}
        # def dfs(word):
        #     if word in memo:
        #         return memo[word]
        #     best=1
        #     for i in range(len(word)):
        #         pred=word[:i]+word[i+1:]
        #         if pred in s:
        #             best=max(best,1+dfs(pred)) #max: a word can have several predecessors, keep the best chain
        #     memo[word]=best
        #     return best
        # res=0
        # for word in words:
        #     if res>=len(word):
        #         break
        #     res=max(res,dfs(word))
        # return res


        #Method 3 - Bottom up DP - TC O(n log n + n * L^2), SC O(n * L)
        #sort by LENGTH (smallest first) so every predecessor is processed before the word that uses it
        #(here the order MATTERS: dp[pred] must already be filled. Recursion didn't care, it fetched what it needed)
        #dp[word] = longest chain ending at word. For each word, remove each char -> if that shorter word
        #is in dp, the chain can extend it: dp[word] = max(dp[word], dp[pred]+1). Same idea as LIS bottom up
        # words.sort(key=len) #smallest first
        # dp={}
        # res=1
        # for word in words:
        #     dp[word]=1
        #     for i in range(len(word)):
        #         pred=word[:i]+word[i+1:]
        #         if pred in dp:
        #             dp[word]=max(dp[word],dp[pred]+1) #word builds on pred: READ pred, WRITE word
        #     res=max(res,dp[word])
        # return res


        #Method 4 - Bottom up DP with bucket sort by length - TC O(n * L^2), SC O(n * L)
        #word length is at most 16 -> put words into 17 buckets by length (index = length) in O(n)
        #instead of sorting in O(n log n). Then go shortest bucket to longest, so every predecessor
        #(1 char shorter) is processed before the word that uses it. Order inside a bucket doesn't matter:
        #words of the same length can't be predecessors of each other
        #(with L <= 16, L^2 <= 256 is a constant -> effectively O(n), but only because of the length limit)
        buckets=[[] for _ in range(17)] #buckets[l] = all words of length l (index 0 unused, lengths are 1..16)
        for word in words:
            buckets[len(word)].append(word) #O(n)

        dp={}
        res=1
        for l in range(1,17): #shortest to longest
            for word in buckets[l]:
                dp[word]=1 #the word alone is a chain of length 1
                for i in range(len(word)): #try removing each char
                    pred=word[:i]+word[i+1:]
                    if pred in dp: #predecessor exists and was already processed (it's in a shorter bucket)
                        dp[word]=max(dp[word],dp[pred]+1) #word builds on pred: READ pred, WRITE word
                res=max(res,dp[word]) #the longest chain can end at any word
        return res
