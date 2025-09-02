class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        h = 0

        while h <= len(haystack) - len(needle):
            n = 0

            while n < len(needle) and needle[n] == haystack[h + n]:
                n = n + 1

            if len(needle) == n:
                return h
            
            h = h + 1

        return -1
           



    
haystack = "mississippi"
needle = "issip"

occurrence = Solution().strStr(haystack, needle)
print(occurrence)
print(enumerate(haystack))