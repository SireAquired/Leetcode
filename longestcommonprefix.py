from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        i = 0
        flag = True
        while flag == True and len(strs[0]) > i:
            for str in strs[1:]:
                
                if len(str) <= i:
                    flag = False
                
                elif strs[0][i] != str[i]:
                    flag = False
            if flag == True:
                i = i + 1
        

        return strs[0][0:i]


# strs = ["a"]
# strs = ["flower","flow","flight"]
# res = Solution().longestCommonPrefix(strs)
# print(res)
i = 4
s = "flower"
print(s[1:i])