class Solution:
    def isValid(self, s: str) -> bool:
        closing_parens = {
            ")": "(",
            "]": "[",
            "}": "{",
        }

        opening_parens = []


        for paren in s:
            if paren in closing_parens:
                if len(opening_parens) == 0:
                    return False
                
                opening = opening_parens.pop()
                if closing_parens[paren] != opening:
                    return False
            else:
                opening_parens.append(paren)

        return len(opening_parens) == 0
  

        

        


s = "()([)]"
res = Solution().isValid(s)
print(res)