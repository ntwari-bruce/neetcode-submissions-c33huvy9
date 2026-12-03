class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # character replacement
        char_set = set(s)
        res = 0
        for c in char_set:
            count, l = 0, 0
            for r in range(len(s)):
                if c == s[r]:
                    count += 1
                
                # check the replacement # meaning we can't replace here
                while (r - l + 1) - count > k:
                    # if the character i am dropping is c, lower the count of c
                    if s[l] == c:
                        count -= 1
                    l += 1 # move the left edge right, with shrinks the window
                
                res = max(res, r - l + 1)
        return res




        
        