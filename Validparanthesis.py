class Solution(object):
    def isValid(self,s: str):
        stack=[]
        closing={')':'(',']':'[','}':'{'}
        for bracket in str:
            if bracket in closing:
                if not stack or stack.pop()!=closing[bracket]:
                    return False
                else:
                    stack.append(bracket)

            return not stack

s=Solution()
str="[{()}]"
print(s.isValid(str))